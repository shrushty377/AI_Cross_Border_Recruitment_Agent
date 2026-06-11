import streamlit as st
from agent import run_agent

# 🔹 Page Config
st.set_page_config(page_title="AI Recruiter Agent", layout="wide")

# 🔹 Title
st.title("🌍 Cross-Border AI Recruiter Agent")

# 🔹 Input JD
jd = st.text_area("Paste Job Description")

# 🎯 Score Filter
min_score = st.slider("🎯 Minimum Score Filter", 0, 100, 60)

# 🔹 Button
if st.button("Find Candidates"):

    if jd.strip() == "":
        st.warning("Please paste a Job Description")
    else:
        with st.spinner("Searching candidates..."):

            riyadh, hyderabad = run_agent(jd)

            # 🔥 AI Ranking (Sort by score)
            riyadh = sorted(riyadh, key=lambda x: x['final'], reverse=True)
            hyderabad = sorted(hyderabad, key=lambda x: x['final'], reverse=True)

            # =========================
            # 🇸🇦 RIYADH SECTION
            # =========================
            st.subheader("🇸🇦 Riyadh Candidates")

            filtered_riyadh = [c for c in riyadh if c['final'] >= min_score]

            if len(filtered_riyadh) == 0:
                st.write("No candidates found")
            else:
                for i, c in enumerate(filtered_riyadh):

                    # 🏆 Ranking Badge
                    if i == 0:
                        badge = "🥇 Top 1"
                    elif i == 1:
                        badge = "🥈 Top 2"
                    elif i == 2:
                        badge = "🥉 Top 3"
                    else:
                        badge = f"#{i+1}"

                    st.markdown(f"### {badge} {c['username']}")
                    st.write("🔗 GitHub Profile:", c["profile"])

                    st.progress(c['final'] / 100)

                    st.write(f"🌍 Cultural Fit Score: {c['cultural']}/100")
                    st.write(f"🧠 Reason: {c['reason']}")

                    st.success(f"🔥 Final Score: {c['final']}/100")
                    st.markdown("---")

            # =========================
            # 🇮🇳 HYDERABAD SECTION
            # =========================
            st.subheader("🇮🇳 Hyderabad Candidates")

            filtered_hyd = [c for c in hyderabad if c['final'] >= min_score]

            if len(filtered_hyd) == 0:
                st.write("No candidates found")
            else:
                for i, c in enumerate(filtered_hyd):

                    if i == 0:
                        badge = "🥇 Top 1"
                    elif i == 1:
                        badge = "🥈 Top 2"
                    elif i == 2:
                        badge = "🥉 Top 3"
                    else:
                        badge = f"#{i+1}"

                    st.markdown(f"### {badge} {c['username']}")
                    st.write("🔗 GitHub Profile:", c["profile"])

                    st.progress(c['final'] / 100)

                    st.write(f"🌍 Cultural Fit Score: {c['cultural']}/100")
                    st.write(f"🧠 Reason: {c['reason']}")

                    st.success(f"🔥 Final Score: {c['final']}/100")
                    st.markdown("---")

            # ==============================
            # ⚖️ COMPARISON VIEW
            # ==============================
            st.markdown("## ⚖️ Compare Candidates")

            all_candidates = filtered_riyadh + filtered_hyd

            if len(all_candidates) >= 2:

                names = [c['username'] for c in all_candidates]

                col1, col2 = st.columns(2)

                with col1:
                    c1_name = st.selectbox("Select Candidate 1", names)

                with col2:
                    c2_name = st.selectbox("Select Candidate 2", names)

                c1 = next(c for c in all_candidates if c['username'] == c1_name)
                c2 = next(c for c in all_candidates if c['username'] == c2_name)

                st.markdown("### 📊 Comparison")

                comp_col1, comp_col2 = st.columns(2)

                with comp_col1:
                    st.markdown(f"### {c1['username']}")
                    st.progress(c1['final'] / 100)
                    st.write("Score:", c1['final'])
                    st.write("Reason:", c1['reason'])

                with comp_col2:
                    st.markdown(f"### {c2['username']}")
                    st.progress(c2['final'] / 100)
                    st.write("Score:", c2['final'])
                    st.write("Reason:", c2['reason'])

            else:
                st.info("Need at least 2 candidates to compare")