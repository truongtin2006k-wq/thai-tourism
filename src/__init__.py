import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import difflib

def make_wide(df):
    """Bảng long -> wide: mỗi dòng một cặp (tỉnh, tháng), mỗi chỉ số một cột."""
    wide = df.pivot_table(
        index=["date", "province_en", "region", "status"],
        columns="measure", values="value", aggfunc="first",
        observed=True,
    ).reset_index()
    wide.columns.name = None
    return wide

def flag_zeros(wide, thresh=0.05):
    """Gắn cờ số 0. Phải giống định nghĩa đã chốt ở mục Missing data của notebook 01."""
    w = wide.copy()
    zero_vt = w["visitors_total"] == 0
    share = zero_vt.groupby(w["date"]).mean()
    w["zero_share_month"] = w["date"].map(share)
    contra = (((w["visitors_foreign"] > 0) & (w["revenue_foreign_mthb"] == 0))
              | ((w["visitors_total"] == 0) & (w["revenue_total_mthb"] > 0))
              | ((w["guests"] == 0) & (w["occupancy_rate_pct"] > 0))
              | ((w["occupancy_rate_pct"] == 0) & (w["guests"] > 0)))
    w["zero_systemic"] = zero_vt & (w["zero_share_month"] >= thresh)
    w["zero_isolated"] = zero_vt & (w["zero_share_month"] < thresh)
    w["zero_contradict"] = contra
    w["zero_suspect"] = w["zero_isolated"] | w["zero_contradict"]
    return w