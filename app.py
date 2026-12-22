import streamlit as st
import pandas as pd
from metro_data import build_graph, get_all_stations
from algorithms import bfs_search, astar_search

# إعداد الصفحة
st.set_page_config(
    page_title="Cairo Metro Navigator | AI Project",
    layout="wide",
    initial_sidebar_state="collapsed",
)

LINE_COLORS = {
    "الخط الأول": "#E63946",
    "الخط الثاني": "#F4A261",
    "الخط الثالث": "#2A9D8F",
}

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Cairo', sans-serif !important;
        direction: rtl;
        text-align: right;
    }

    .stApp {
        background-color: #0E1117;
        color: #E6EDF3;
    }

    .hero-box {
        background: linear-gradient(135deg, #161B22 0%, #0D1117 100%);
        border: 1px solid #30363D;
        border-radius: 16px;
        padding: 28px 32px;
        margin-bottom: 24px;
    }
    .hero-title {
        font-size: 28px;
        font-weight: 800;
        color: #FFFFFF;
        margin-bottom: 6px;
    }
    .hero-subtitle {
        font-size: 15px;
        color: #8B949E;
        margin: 0;
    }

    .algo-card {
        background-color: #161B22;
        border: 1px solid #30363D;
        border-radius: 14px;
        padding: 20px;
        margin-bottom: 16px;
    }
    .algo-card.astar {
        border-top: 3px solid #2A9D8F;
    }
    .algo-card.bfs {
        border-top: 3px solid #58A6FF;
    }
    .card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 16px;
    }
    .card-title {
        font-size: 18px;
        font-weight: 700;
        color: #FFFFFF;
    }
    .badge {
        font-size: 12px;
        font-weight: 600;
        padding: 4px 10px;
        border-radius: 20px;
        background-color: #21262D;
        color: #C9D1D9;
        border: 1px solid #30363D;
    }

    .metrics-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
        margin-bottom: 14px;
    }
    .metric-item {
        background-color: #0D1117;
        border: 1px solid #21262D;
        border-radius: 10px;
        padding: 12px;
        text-align: center;
    }
    .metric-value {
        font-size: 20px;
        font-weight: 800;
        color: #FFFFFF;
    }
    .metric-label {
        font-size: 12px;
        color: #8B949E;
        margin-top: 2px;
    }

    .perf-strip {
        font-size: 13px;
        color: #8B949E;
        background-color: #0D1117;
        padding: 8px 14px;
        border-radius: 8px;
        display: flex;
        justify-content: space-between;
        border: 1px solid #21262D;
    }
    .perf-strip strong {
        color: #E6EDF3;
    }

    .timeline-container {
        margin-top: 12px;
        padding-right: 8px;
    }
    .timeline-step {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 7px 0;
        border-right: 2px solid #30363D;
        padding-right: 16px;
        position: relative;
        font-size: 14px;
    }
    .timeline-dot {
        width: 10px;
        height: 10px;
        border-radius: 50%;
        position: absolute;
        right: -6px;
        top: 50%;
        transform: translateY(-50%);
    }
    .line-tag {
        font-size: 11px;
        padding: 2px 8px;
        border-radius: 12px;
        color: #FFFFFF;
        font-weight: 600;
    }
    .transfer-alert {
        background-color: rgba(244, 162, 97, 0.12);
        border: 1px solid rgba(244, 162, 97, 0.4);
        color: #F4A261;
        padding: 8px 12px;
        border-radius: 8px;
        font-size: 13px;
        font-weight: 600;
        margin: 8px 0;
    }

    div.stButton > button {
        background-color: #2A9D8F;
        color: white;
        font-weight: 700;
        border: none;
        border-radius: 10px;
        padding: 10px 24px;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        background-color: #21867A;
        color: white;
    }

    footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)


def render_timeline(path):
    html = '<div class="timeline-container">'
    for i, (station, line) in enumerate(path):
        color = LINE_COLORS.get(line, "#8B949E")
        if i > 0 and path[i - 1][1] != line:
            html += f'<div class="transfer-alert">تبديل خط: الانتقال إلى {line} من محطة {station} (+5 دقائق)</div>'
        else:
            html += f'<div class="timeline-step"><div class="timeline-dot" style="background-color: {color};"></div><span><strong>{station}</strong></span><span class="line-tag" style="background-color: {color};">{line}</span></div>'
    html += "</div>"
    return html
    html = '<div class="timeline-container">'
    for i, (station, line) in enumerate(path):
        color = LINE_COLORS.get(line, "#8B949E")
        if i > 0 and path[i - 1][1] != line:
            html += f"""
            <div class="transfer-alert">
                تبديل خط: الانتقال إلى {line} من محطة {station} (+5 دقائق)
            </div>
            """
        else:
            html += f"""
            <div class="timeline-step">
                <div class="timeline-dot" style="background-color: {color};"></div>
                <span><strong>{station}</strong></span>
                <span class="line-tag" style="background-color: {color};">{line}</span>
            </div>
            """
    html += "</div>"
    return html


def render_algo_card(title, badge_text, card_class, result):
    st.markdown(
        f"""
        <div class="algo-card {card_class}">
            <div class="card-header">
                <div class="card-title">{title}</div>
                <div class="badge">{badge_text}</div>
            </div>
            <div class="metrics-grid">
                <div class="metric-item">
                    <div class="metric-value">{result['stations_count']}</div>
                    <div class="metric-label">محطة</div>
                </div>
                <div class="metric-item">
                    <div class="metric-value">{result['transfers']}</div>
                    <div class="metric-label">تبديلات</div>
                </div>
                <div class="metric-item">
                    <div class="metric-value">{result['est_time']} د</div>
                    <div class="metric-label">الوقت المقدر</div>
                </div>
            </div>
            <div class="perf-strip">
                <span>العقد المفحوصة: <strong>{result['nodes_explored']}</strong></span>
                <span>زمن التنفيذ: <strong>{result['exec_time_ms']:.3f} ms</strong></span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    with st.expander("عرض تفاصيل المسار", expanded=True):
        st.markdown(render_timeline(result["path"]), unsafe_allow_html=True)


st.markdown(
    """
    <div class="hero-box">
        <div class="hero-title">Cairo Metro Intelligent Route Finder</div>
        <p class="hero-subtitle">مقارنة عملية بين خوارزمية البحث غير المستنير (BFS) والبحث المستنير (A*) في إيجاد أفضل مسار بين محطات مترو القاهرة</p>
    </div>
    """,
    unsafe_allow_html=True,
)

graph, station_to_lines = build_graph()
stations = get_all_stations()

ctrl_col1, ctrl_col2, ctrl_col3 = st.columns([2, 2, 1])
with ctrl_col1:
    start_station = st.selectbox(
        "محطة القيام",
        stations,
        index=stations.index("حلوان") if "حلوان" in stations else 0,
    )
with ctrl_col2:
    goal_station = st.selectbox(
        "محطة الوصول",
        stations,
        index=stations.index("عدلي منصور") if "عدلي منصور" in stations else 1,
    )
with ctrl_col3:
    st.markdown("<br>", unsafe_allow_html=True)
    run_btn = st.button("تحليل المسار", use_container_width=True)

if run_btn:
    if start_station == goal_station:
        st.warning("الرجاء اختيار محطتين مختلفتين للمقارنة.")
    else:
        bfs_res = bfs_search(graph, station_to_lines, start_station, goal_station)
        astar_res = astar_search(graph, station_to_lines, start_station, goal_station)

        st.markdown("<br>", unsafe_allow_html=True)

        # عرض النتائج جنباً إلى جنب
        col_left, col_right = st.columns(2)
        with col_left:
            render_algo_card("Breadth-First Search", "Uninformed", "bfs", bfs_res)
        with col_right:
            render_algo_card("A* Search", "Informed + Heuristic", "astar", astar_res)

        # قسم المقارنة البيانية
        st.markdown("<br>", unsafe_allow_html=True)
        st.subheader("مقارنة كفاءة البحث")

        chart_col, summary_col = st.columns([2, 1])
        with chart_col:
            df = pd.DataFrame(
                {
                    "الخوارزمية": ["BFS", "A*"],
                    "العقد المفحوصة (Nodes Explored)": [
                        bfs_res["nodes_explored"],
                        astar_res["nodes_explored"],
                    ],
                }
            ).set_index("الخوارزمية")
            st.bar_chart(df, color="#2A9D8F", height=240)

        with summary_col:
            diff = bfs_res["nodes_explored"] - astar_res["nodes_explored"]
            if diff > 0:
                ratio = (diff / bfs_res["nodes_explored"]) * 100
                st.markdown(
                    f"""
                    <div class="algo-card astar">
                        <div class="card-title" style="margin-bottom:8px;">ملخص الأداء</div>
                        <p style="font-size:14px; color:#C9D1D9; line-height:1.7;">
                            حققت خوارزمية <strong>A*</strong> كفاءة أعلى في البحث، حيث فحصت عدد عقد أقل بـ
                            <strong>{diff} عقدة</strong> (تحسن بنسبة <strong>{ratio:.1f}%</strong> تقريباً)
                            مقارنة بـ BFS بفضل استخدام دالة الـ Heuristic.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            elif diff < 0:
                st.markdown(
                    f"""
                    <div class="algo-card bfs">
                        <div class="card-title" style="margin-bottom:8px;">ملخص الأداء</div>
                        <p style="font-size:14px; color:#C9D1D9; line-height:1.7;">
                            في هذا المسار المحدد، فحصت خوارزمية <strong>BFS</strong> عدد عقد أقل بـ
                            <strong>{abs(diff)} عقدة</strong> مقارنة بـ A*.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.info("فحصت الخوارزميتان نفس العدد من العقد في هذا المسار.")