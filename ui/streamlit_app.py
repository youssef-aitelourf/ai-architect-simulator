"""
Streamlit Web Interface for AI Architect Simulator

Beautiful, interactive web UI for exploring AI architecture recommendations.
"""
import sys
from pathlib import Path
from typing import List

import streamlit as st

# Ensure project root is on sys.path when running in Streamlit Cloud
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from models import (
    UseCase,
    DataType,
    DataVolume,
    UpdateFrequency,
    Budget,
    Latency,
    Privacy,
    QualityPriority,
    Strategy
)
from core import DecisionEngine


# Page config
st.set_page_config(
    page_title="AI Architect Simulator",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        padding: 1rem;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .strategy-card {
        padding: 1.5rem;
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        margin: 1rem 0;
    }
    .recommended {
        border-color: #4CAF50;
        background-color: #f1f8f4;
    }
    .alternative {
        border-color: #2196F3;
        background-color: #f1f8ff;
    }
    .score-high {
        color: #4CAF50;
        font-weight: bold;
    }
    .score-medium {
        color: #FF9800;
        font-weight: bold;
    }
    .score-low {
        color: #f44336;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


def get_score_class(score: float) -> str:
    """Get CSS class for score color"""
    if score >= 70:
        return "score-high"
    elif score >= 50:
        return "score-medium"
    else:
        return "score-low"


def render_strategy_card(score, is_recommended=False, is_alternative=False, show_expander=True):
    """Render a strategy score card"""
    card_class = "strategy-card"
    if is_recommended:
        card_class += " recommended"
        badge = "🎯 RECOMMENDED"
    elif is_alternative:
        card_class += " alternative"
        badge = "🔄 ALTERNATIVE"
    else:
        badge = ""
    
    score_class = get_score_class(score.score)
    
    st.markdown(f'<div class="{card_class}">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    with col1:
        st.subheader(f"{score.strategy.display_name()}")
        if badge:
            st.markdown(f"**{badge}**")
    with col2:
        st.markdown(f'<p class="{score_class}" style="font-size: 2rem; text-align: right;">{score.score:.0f}/100</p>', unsafe_allow_html=True)
    
    st.markdown(f"*{score.strategy.description()}*")
    
    if show_expander:
        with st.expander("📊 See Analysis"):
            st.markdown("**Why this score?**")
            for reason in score.reasons:
                st.markdown(f"- {reason}")
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**✅ Pros:**")
                for pro in score.pros:
                    st.markdown(f"- {pro}")
            
            with col2:
                st.markdown("**⚠️ Cons:**")
                for con in score.cons:
                    st.markdown(f"- {con}")
    else:
        # Show details directly without expander (for nested contexts)
        st.markdown("**Why this score?**")
        for reason in score.reasons:
            st.markdown(f"- {reason}")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**✅ Pros:**")
            for pro in score.pros:
                st.markdown(f"- {pro}")
        
        with col2:
            st.markdown("**⚠️ Cons:**")
            for con in score.cons:
                st.markdown(f"- {con}")
    
    st.markdown('</div>', unsafe_allow_html=True)


def main():
    """Main Streamlit app"""
    
    # Header
    st.markdown('<h1 class="main-header">🏗️ AI Architect Simulator</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    ### Find the perfect LLM architecture for your use case
    
    Answer a few questions about your project, and I'll recommend the best strategy:
    - **Fine-Tuning**: Train a custom model
    - **RAG**: Retrieval-Augmented Generation
    - **Vector DB**: Semantic search only
    - **Hybrid**: Combine multiple approaches
    """)
    
    st.markdown("---")
    
    # Sidebar for inputs
    with st.sidebar:
        st.header("📋 Your Requirements")
        
        # Data types
        st.subheader("1. Data Types")
        data_type_options = {dt.value: dt for dt in DataType}
        selected_data_types = st.multiselect(
            "What type(s) of data?",
            options=list(data_type_options.keys()),
            default=["text"]
        )
        data_types = [data_type_options[dt] for dt in selected_data_types]
        
        # Data volume
        st.subheader("2. Data Volume")
        volume_map = {
            "Small (< 1GB)": DataVolume.SMALL,
            "Medium (1GB - 100GB)": DataVolume.MEDIUM,
            "Large (> 100GB)": DataVolume.LARGE
        }
        data_volume = st.select_slider(
            "How much data?",
            options=list(volume_map.keys()),
            value="Medium (1GB - 100GB)"
        )
        data_volume = volume_map[data_volume]
        
        # Update frequency
        st.subheader("3. Update Frequency")
        freq_map = {
            "Static (never/rarely)": UpdateFrequency.STATIC,
            "Low (monthly)": UpdateFrequency.LOW,
            "Medium (weekly)": UpdateFrequency.MEDIUM,
            "High (daily+)": UpdateFrequency.HIGH
        }
        update_frequency = st.select_slider(
            "How often does data change?",
            options=list(freq_map.keys()),
            value="Low (monthly)"
        )
        update_frequency = freq_map[update_frequency]
        
        # Budget
        st.subheader("4. Budget")
        budget_map = {
            "Low (< $500/mo)": Budget.LOW,
            "Medium ($500-$5k/mo)": Budget.MEDIUM,
            "High (> $5k/mo)": Budget.HIGH
        }
        budget = st.select_slider(
            "Monthly budget?",
            options=list(budget_map.keys()),
            value="Medium ($500-$5k/mo)"
        )
        budget = budget_map[budget]
        
        # Latency
        st.subheader("5. Latency")
        latency_map = {
            "Real-time (< 100ms)": Latency.REALTIME,
            "Fast (< 1s)": Latency.FAST,
            "Moderate (1-5s)": Latency.MODERATE,
            "Relaxed (> 5s)": Latency.RELAXED
        }
        latency = st.select_slider(
            "Response time requirement?",
            options=list(latency_map.keys()),
            value="Fast (< 1s)"
        )
        latency = latency_map[latency]
        
        # Privacy
        st.subheader("6. Privacy")
        privacy_map = {
            "Public": Privacy.PUBLIC,
            "Sensitive": Privacy.SENSITIVE,
            "Confidential": Privacy.CONFIDENTIAL
        }
        privacy = st.radio(
            "Privacy level?",
            options=list(privacy_map.keys())
        )
        privacy = privacy_map[privacy]
        
        # Quality priority
        st.subheader("7. Priority")
        quality_map = {
            "Precision": QualityPriority.PRECISION,
            "Speed": QualityPriority.SPEED,
            "Balanced": QualityPriority.BALANCED
        }
        quality_priority = st.radio(
            "What matters most?",
            options=list(quality_map.keys()),
            index=2
        )
        quality_priority = quality_map[quality_priority]
        
        # Domain specific
        st.subheader("8. Domain Knowledge")
        domain_specific = st.checkbox(
            "Requires specialized domain knowledge?",
            value=False
        )
        
        # Optional description
        description = st.text_area(
            "Description (optional)",
            placeholder="Briefly describe your use case..."
        )
        if not description.strip():
            description = None
        
        analyze_button = st.button("🚀 Analyze", type="primary", use_container_width=True)
    
    # Main content
    if not data_types:
        st.info("👈 Please select at least one data type in the sidebar to get started!")
        return
    
    if analyze_button:
        # Create use case
        use_case = UseCase(
            data_types=data_types,
            data_volume=data_volume,
            update_frequency=update_frequency,
            budget=budget,
            latency=latency,
            privacy=privacy,
            quality_priority=quality_priority,
            domain_specific=domain_specific,
            description=description
        )
        
        # Get recommendation
        with st.spinner("🔍 Analyzing your requirements..."):
            engine = DecisionEngine()
            recommendation = engine.evaluate(use_case)
        
        # Display results
        st.success("✅ Analysis Complete!")
        
        # Summary
        st.markdown("### 📊 Summary")
        st.info(recommendation.summary)
        
        # Recommended strategy
        st.markdown("---")
        st.markdown("### 🎯 Recommended Strategy")
        recommended_score = next(
            s for s in recommendation.all_scores 
            if s.strategy == recommendation.recommended_strategy
        )
        render_strategy_card(recommended_score, is_recommended=True)
        
        # Alternative
        st.markdown("### 🔄 Alternative Option")
        alternative_score = next(
            s for s in recommendation.all_scores 
            if s.strategy == recommendation.alternative
        )
        render_strategy_card(alternative_score, is_alternative=True)
        
        # All scores
        st.markdown("---")
        st.markdown("### 📈 All Strategy Scores")
        
        # Create comparison chart
        import pandas as pd
        chart_data = pd.DataFrame([
            {"Strategy": s.strategy.display_name(), "Score": s.score}
            for s in sorted(recommendation.all_scores, key=lambda x: x.score, reverse=True)
        ])
        st.bar_chart(chart_data.set_index("Strategy"))
        
        # Detailed breakdown
        with st.expander("🔍 See Detailed Analysis for All Strategies"):
            for score in sorted(recommendation.all_scores, key=lambda x: x.score, reverse=True):
                if score.strategy not in [recommendation.recommended_strategy, recommendation.alternative]:
                    render_strategy_card(score, show_expander=False)
        
        # Use case summary
        with st.expander("📋 Your Use Case Summary"):
            st.code(str(use_case))


if __name__ == "__main__":
    main()
