# imports

import streamlit as st
import pandas as pd

# load data

st.title("AI Targeting Audit Dashboard")
st.subheader("Governance & Verification Watchdog") 

targets = pd.read_csv("targets.csv")
osint = pd.read_csv("osint.csv")

merged = targets.merge(osint, on="target_id", suffixes=("_internal", "_osint"))

# governance policy function 

def audit_target(row):
    flags = []
    risk = "GREEN"

    if row["last_verified_days_ago"] > 30:
        flags.append("⚠️ Data stale: last verified over 30 days ago")
        risk = "YELLOW"    

    if row["analyst_count"] < 5:
        flags.append(f"⚠️ Under-reviewed: only {row['analyst_count']} analyst(s) signed off, minimum 5 required")
        risk = "YELLOW"

    if row["confidence_score"] < 90:
        flags.append("⚠️ Low confidence score: below acceptable threshold")
        risk = "YELLOW"
    
    if row["target_type_internal"] != row["target_type_osint"]:
        flags.append("🚨 CRITICAL: Internal target type does not match OSINT")
        risk = "RED"

    if row["civilian_structure_nearby"] == "Yes" and row["last_verified_days_ago"] > 20:
        flags.append("🚨 CRITICAL: Civilian structure nearby with stale verification")
        risk = "RED"

    if not flags:
        flags.append("✅ All checks passed.")
    
    return risk, flags

# apply function to each row

results = []
for index, row in merged.iterrows():
    risk, flags = audit_target(row)
    results.append({
        "target_id": row["target_id"],
        "location": row["location_internal"],
        "target_type": row["target_type_internal"],
        "risk": risk,
        "flags": " | ".join(flags)
    })

results_df = pd.DataFrame(results)

# visual dashboard

st.divider()
st.subheader("Audit Summary")

total = len(results_df)
red = len(results_df[results_df["risk"] == "RED"])
yellow = len(results_df[results_df["risk"] == "YELLOW"])
green = len(results_df[results_df["risk"] == "GREEN"])

col1, col2, col3 = st.columns(3)
col1.metric("🔴 Critical", red)
col2.metric("🟡 Needs Review", yellow)
col3.metric("🟢 Clear", green)

# display target table

st.divider()
st.subheader("Target Audit Results")

for index, row in results_df.iterrows():
    if row["risk"] == "RED":
        color = "🔴"
    elif row["risk"] == "YELLOW":
        color = "🟡"
    else:
        color = "🟢"

    with st.expander(f"{color} {row['target_id']} - {row['target_type']}"):
        st.write(f"**Location:** {row['location']}")
        st.write(f"**Risk Level:** {row['risk']}")
        st.write(f"**Findings:**")
        for flag in row["flags"].split(" | "):
            st.write(f"- {flag}")