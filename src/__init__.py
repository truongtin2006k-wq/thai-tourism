import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import difflib

def make_wide(df):
    wide = df.pivot_table(
        index=["date", "province_en", "region", "status"],
        columns="measure", values="value", aggfunc="first",
        observed=True,
    ).reset_index()
    wide.columns.name = None
    return wide

def flag_zeros(wide, thresh=0.05):
    """Gắn cờ số 0."""
    w = wide.copy()
    zero_vt = w["visitors_total"] == 0
    share = zero_vt.groupby(w["date"]).mean() 
    w["zero_share_month"] = w["date"].map(share) # tháng có bao nhiêu % dòng bị 0
    # Bắt mâu thuẫn
    contra = (((w["visitors_foreign"] > 0) & (w["revenue_foreign_mthb"] == 0))
              | ((w["visitors_total"] == 0) & (w["revenue_total_mthb"] > 0))
              | ((w["guests"] == 0) & (w["occupancy_rate_pct"] > 0))
              | ((w["occupancy_rate_pct"] == 0) & (w["guests"] > 0)))
    w["zero_systemic"] = zero_vt & (w["zero_share_month"] >= thresh)
    w["zero_isolated"] = zero_vt & (w["zero_share_month"] < thresh)
    w["zero_contradict"] = contra  # Số 0 mâu thuẫn nội bộ
    w["zero_suspect"] = w["zero_isolated"] | w["zero_contradict"] # Số 0 đáng nghi
    return w

# ---------- Đặc trưng cho câu ML ----------
KEY = ["province_en", "segment", "date"]
SEG = {"thai": ("visitors_thai", "revenue_thai_mthb"),
       "foreign": ("visitors_foreign", "revenue_foreign_mthb")}

FEATURES_NUM = ["lag1", "lag2", "lag3", "lag12", "mean3", "log_vis_l1", "foreign_share_l1", "occ_l1"]
FEATURES_CAT = ["month", "segment", "region"]
FEATURES = FEATURES_NUM + FEATURES_CAT
# Cột cùng tháng với mục tiêu: không bao giờ được đưa vào đặc trưng
LEAK_COLS = ["rpv", "y", "visitors", "revenue_mthb", "occupancy_rate_pct",
             "visitors_total", "visitors_foreign", "foreign_share", "status"]
GROUPS = {"lịch sử chi tiêu": ["lag1", "lag2", "lag3", "lag12", "mean3"],
          "quy mô lượt khách": ["log_vis_l1"],
          "cơ cấu khách": ["foreign_share_l1", "segment"],
          "mức lấp đầy": ["occ_l1"],
          "mùa vụ": ["month"],
          "vùng": ["region"]}


def build_panel(wide):
    """wide -> panel (tỉnh, phân khúc, tháng) với chi tiêu trung bình mỗi lượt khách (baht)."""
    parts = []
    for seg, (v, r) in SEG.items():
        d = wide[["date", "province_en", "region", "status", "occupancy_rate_pct",
                  "visitors_total", "visitors_foreign"]].copy()
        d["segment"] = seg
        d["visitors"] = wide[v].values
        d["revenue_mthb"] = wide[r].values
        parts.append(d)
    p = pd.concat(parts, ignore_index=True)
    valid = (p["visitors"] > 0) & (p["revenue_mthb"] > 0)       # log chỉ xác định khi cả hai > 0
    p["rpv"] = np.where(valid, p["revenue_mthb"] * 1e6 / p["visitors"].where(p["visitors"] > 0), np.nan)
    p["y"] = np.log(p["rpv"])
    p["foreign_share"] = p["visitors_foreign"] / p["visitors_total"].where(p["visitors_total"] > 0)
    return p.sort_values(KEY).reset_index(drop=True)


def check_grid(panel):
    """Mỗi (tỉnh, phân khúc) phải có các tháng liên tiếp thì shift(12) mới là cùng tháng năm trước."""
    mi = panel["date"].dt.year * 12 + panel["date"].dt.month
    step = mi.groupby([panel["province_en"], panel["segment"]]).diff().dropna()
    assert (step == 1).all(), "Lưới tháng bị đứt"


def build_features(panel):
    """Mọi đặc trưng của tháng t chỉ dùng thông tin đến hết tháng t-1."""
    p = panel.sort_values(KEY).copy()
    g = p.groupby(["province_en", "segment"], sort=False)
    for k in (1, 2, 3, 12):
        p[f"lag{k}"] = g["y"].shift(k)
    p["mean3"] = p[["lag1", "lag2", "lag3"]].mean(axis=1, skipna=False)
    v1 = g["visitors"].shift(1)
    p["log_vis_l1"] = np.log(v1.where(v1 > 0))
    p["foreign_share_l1"] = g["foreign_share"].shift(1)
    p["occ_l1"] = g["occupancy_rate_pct"].shift(1)
    p["month"] = p["date"].dt.month
    return p
