
import streamlit as st
import json
import pandas as pd
import plotly.graph_objects as go

def render_dashboard(data: dict):
    """Renders the main dashboard from the report data."""

    model_id = data.get("metadata", {}).get("metrics", {}).get("model_id", "N/A")
    st.title(f"AI Model Evaluation Dashboard")
    st.header(f"Model: `{model_id}`")

    # --- Overall Scores ---
    st.subheader("Overall Scores")
    scores = {name: results.get('score') for name, results in data.items()
              if isinstance(results, dict) and results.get('score') is not None}

    if scores:
        # Radar Chart
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=list(scores.values()),
            theta=list(scores.keys()),
            fill='toself',
            name='Score'
        ))
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 1])),
            showlegend=False,
            title="Analyzer Scores Radar Chart"
        )
        st.plotly_chart(fig, use_container_width=True)

        # Bar Chart
        score_df = pd.DataFrame(list(scores.items()), columns=['Analyzer', 'Score']).sort_values('Score')
        st.bar_chart(score_df.set_index('Analyzer'))
    else:
        st.warning("No scores found in the report to display.")

    # --- Detailed Analyzer Sections ---
    st.subheader("Detailed Analysis")
    for name, results in data.items():
        if not isinstance(results, dict):
            continue

        with st.expander(f"{name.replace('_', ' ').title()} Analysis"):
            score = results.get('score')
            if score is not None:
                st.metric(label="Score", value=f"{score:.2f}")

            # Metrics
            metrics = results.get('metrics', {})
            if metrics:
                st.markdown("#### Metrics")
                st.table(pd.DataFrame(list(metrics.items()), columns=['Metric', 'Value']))

            # Warnings
            warnings = results.get('warnings', [])
            if warnings:
                st.markdown("#### Warnings")
                for warning in warnings:
                    st.warning(warning)

            # Errors
            errors = results.get('errors', [])
            if errors:
                st.markdown("#### Errors")
                for error in errors:
                    st.error(error)

def main():
    """The main function to run the Streamlit app."""
    st.set_page_config(page_title="AI Model Evaluation Dashboard", layout="wide")

    st.sidebar.title("Navigation")
    uploaded_file = st.sidebar.file_uploader("Upload Evaluation Report (JSON)", type="json")

    if uploaded_file is not None:
        try:
            report_data = json.load(uploaded_file)
            render_dashboard(report_data)
        except json.JSONDecodeError:
            st.error("Invalid JSON file. Please upload a valid report.")
        except Exception as e:
            st.error(f"An error occurred while processing the report: {e}")
    else:
        st.info("Please upload a JSON evaluation report to begin.")
        st.markdown("""
        **How to use:**
        1. Run the main analysis script to generate a report:
           ```bash
           python main.py --provider <provider> --model <model>
           ```
        2. This will create an `evaluation_report.json` file.
        3. Upload that file using the uploader in the sidebar to view the dashboard.
        """)

if __name__ == "__main__":
    # To run this dashboard:
    # 1. Make sure you have streamlit installed: `pip install streamlit`
    # 2. Run the command: `streamlit run dashboard/dashboard.py`
    main()
