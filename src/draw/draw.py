# -*- coding: utf-8 -*-
"""
图 3.3-1  机载 GNSS 多域观测特征测量原理示意图 —— Plotly 复现
(a) 相关域：峰位与两侧不对称度   (b) 眼图域：开口与交叉点
(c) 时频域：异常带宽与持续时间   (d) 跟踪域：鉴别器输出偏离
"""

import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

BLUE, ORANGE, LBLUE, GREY = "#2b6cb0", "#d95f02", "#a8c8e8", "#9aa5b1"


def double_arrow(fig, x, y, ax, ay, xref, yref, color, width=1.4):
    """在子图内画双向箭头：(x,y)、(ax,ay) 均为数据坐标。"""
    fig.add_annotation(
        x=x, y=y, ax=ax, ay=ay,
        xref=xref, yref=yref, axref=xref, ayref=yref,  # axref 必须 == xref
        showarrow=True, text="",
        arrowside="end+start",  # flaglist 用 '+' 连接
        arrowhead=2, startarrowhead=2, startarrowsize=1,
        arrowwidth=width, arrowcolor=color,
    )


def panel_title(fig, xdomain_ref, ydomain_ref, text, y=-0.19):
    """面板标题：锚定在子图自身域的中心、底边下方 y 处（不受缩放影响）。"""
    fig.add_annotation(
        xref=xdomain_ref, yref=ydomain_ref, x=0.5, y=y,
        text=text, showarrow=False,
        xanchor="center", yanchor="middle",
        font=dict(size=14)
    )


def draw():
    fig = make_subplots(
        rows=2, cols=2,
        horizontal_spacing=0.10,
        vertical_spacing=0.20
    )

    # ============================== (a) 相关域 ==============================
    xa = np.linspace(0, 10, 600)
    ref_peak, shift_peak = 4.5, 6.3

    # 对称的参考相关峰（虚线）
    y_ref = np.maximum(0.0, 1.0 - np.abs(xa - ref_peak) / ref_peak)
    # 峰值偏移、两侧不对称的相关峰（实线）
    y_shift = np.where(
        xa <= shift_peak,
        0.93 * xa / shift_peak,
        0.93 * ((10 - xa) / (10 - shift_peak)) ** 0.85
    )

    fig.add_trace(
        go.Scatter(
            x=xa, y=y_ref, mode="lines", name="参考峰",
            line=dict(color=BLUE, width=2, dash="dash")
        ),
        row=1, col=1
    )
    fig.add_trace(
        go.Scatter(
            x=xa, y=y_shift, mode="lines", name="偏移峰",
            line=dict(color=ORANGE, width=2.5)
        ),
        row=1, col=1
    )

    # 超前 / 峰位 / 滞后 三个采样点
    gate_x = np.array([3.2, 6.3, 7.4])
    fig.add_trace(
        go.Scatter(
            x=gate_x, y=np.interp(gate_x, xa, y_shift),
            mode="markers", name="",
            marker=dict(
                color=ORANGE, size=7,
                line=dict(color="white", width=1)
            )
        ),
        row=1, col=1
    )

    for gx in (3.2, 4.5, 7.4):  # 三条虚线
        fig.add_shape(
            type="line", x0=gx, x1=gx, y0=0, y1=1.06,
            row=1, col=1,
            line=dict(color=GREY, width=1, dash="dash")
        )

    # 顶部双向箭头：峰值偏移量
    double_arrow(fig, ref_peak, 1.03, shift_peak, 1.03, "x", "y", "#555", width=1.2)

    fig.add_annotation(
        x=1.9, y=0.60, text="参考峰", xref="x", yref="y",
        showarrow=False, font=dict(color=BLUE, size=13)
    )
    fig.add_annotation(
        x=7.0, y=1.02, text="偏移峰", xref="x", yref="y",
        showarrow=False, font=dict(color=ORANGE, size=13)
    )

    fig.update_xaxes(
        row=1, col=1, range=[-0.4, 10.6],
        tickvals=[3.2, 4.5, 7.4],
        ticktext=["超前", "峰位", "滞后"],
        title_text="码延迟", tickfont=dict(size=13),
        showgrid=False, zeroline=False
    )
    fig.update_yaxes(
        row=1, col=1, range=[0, 1.18], title_text="相关幅度",
        showticklabels=False, showgrid=False, zeroline=False
    )

    # ============================== (b) 眼图域 ==============================
    t = np.linspace(0, 2, 900)
    for s, ph in [
        (1.0, 0.0), (-1.0, 0.0), (0.92, 0.05),
        (-0.92, -0.05), (0.80, 0.10), (-0.80, -0.10)
    ]:
        fig.add_trace(
            go.Scatter(
                x=t, y=s * np.cos(np.pi * t + ph),
                mode="lines", name="", hoverinfo="skip",
                line=dict(color=BLUE, width=1.6)
            ),
            row=1, col=2
        )

    # 竖向双向箭头：眼图开口
    double_arrow(fig, 1.0, -0.9, 1.0, 0.9, "x2", "y2", BLUE, width=1.6)

    fig.add_annotation(
        x=1.09, y=0.0, text="开口", xref="x2", yref="y2",
        showarrow=False, font=dict(color=BLUE, size=13)
    )
    # 箭头指向右侧交叉点
    fig.add_annotation(
        x=1.5, y=0.02, ax=1.68, ay=0.82,
        xref="x2", yref="y2", axref="x2", ayref="y2",
        text="交叉点", showarrow=True,
        arrowhead=2, arrowwidth=1.2, arrowcolor=ORANGE,
        font=dict(color=ORANGE, size=13)
    )

    fig.update_xaxes(
        row=1, col=2, range=[0, 2], title_text="码片时间",
        showticklabels=False, showgrid=False, zeroline=False
    )
    fig.update_yaxes(
        row=1, col=2, range=[-1.25, 1.35], title_text="幅度",
        showticklabels=False, showgrid=False, zeroline=False
    )

    # ============================== (c) 时频域 ==============================
    n = 7
    for i in range(n):  # 阶梯状时频单元
        x0, x1 = i + 0.04, i + 0.96
        yb, yt = 0.50 * i, 0.50 * i + 1.0
        fig.add_trace(
            go.Scatter(
                x=[x0, x1, x1, x0, x0],
                y=[yb, yb, yt, yt, yb],
                mode="lines", fill="toself",
                fillcolor=LBLUE,
                line=dict(color="#5b8db8", width=1.3),
                name="", hoverinfo="skip"
            ),
            row=2, col=1
        )

    fig.add_shape(
        type="line", x0=7, x1=7, y0=-0.85, y1=3.6, row=2, col=1,
        line=dict(color=GREY, width=1, dash="dash")
    )

    # 箭头指向最高的时频单元
    fig.add_annotation(
        x=6.5, y=4.0, ax=4.2, ay=4.55,
        xref="x3", yref="y3", axref="x3", ayref="y3",
        text="超限时频单元", showarrow=True,
        arrowhead=2, arrowwidth=1.2, arrowcolor=ORANGE,
        font=dict(color=ORANGE, size=13)
    )

    # 竖向双向箭头：带宽
    double_arrow(fig, 7.15, 3.0, 7.15, 4.0, "x3", "y3", ORANGE)
    fig.add_annotation(
        x=7.35, y=3.5, text="带宽", xref="x3", yref="y3",
        showarrow=False, font=dict(color=ORANGE, size=13)
    )

    # 横向双向箭头：持续时间
    double_arrow(fig, 6.95, -0.5, 0.05, -0.5, "x3", "y3", ORANGE)
    fig.add_annotation(
        x=3.5, y=-0.15, text="持续时间", xref="x3", yref="y3",
        showarrow=False, font=dict(color=ORANGE, size=13)
    )

    fig.update_xaxes(
        row=2, col=1, range=[0, 7.75], title_text="时间",
        showticklabels=False, showgrid=False, zeroline=False
    )
    fig.update_yaxes(
        row=2, col=1, range=[-0.9, 4.9], title_text="频率",
        showticklabels=False, showgrid=False, zeroline=False
    )

    # ============================== (d) 跟踪域 ==============================
    n = 26
    xe = np.arange(n)
    base = 0.40 + 0.05 * np.sin(np.arange(n) * 1.7) + 0.03 * np.cos(np.arange(n) * 0.9)
    rise = np.zeros(n)
    rise[10:21] = np.linspace(0.05, 1.30, 11)  # 逐渐爬升
    rise[21:] = np.linspace(1.30, 1.12, 5)  # 峰值后小幅回落
    ye = base + rise

    # 正常参考区间（浅蓝带）
    fig.add_trace(
        go.Scatter(
            x=[-0.6, 25.6, 25.6, -0.6], y=[0.20, 0.20, 0.65, 0.65],
            mode="lines", fill="toself", fillcolor="#dbeafe",
            line=dict(width=0), name="", hoverinfo="skip"
        ),
        row=2, col=2
    )
    fig.add_trace(
        go.Scatter(
            x=xe, y=ye, mode="lines+markers", name="",
            line=dict(color=ORANGE, width=2),
            marker=dict(
                color=ORANGE, size=6,
                line=dict(color="white", width=1)
            )
        ),
        row=2, col=2
    )

    fig.add_annotation(
        x=2.0, y=0.42, text="正常参考区间", xref="x4", yref="y4",
        showarrow=False, font=dict(color="#2563a8", size=12)
    )

    # 竖向双向箭头：偏离幅度
    double_arrow(fig, 20.3, 0.68, 20.3, 1.72, "x4", "y4", ORANGE)
    fig.add_annotation(
        x=20.9, y=1.2, text="偏离", xref="x4", yref="y4",
        showarrow=False, font=dict(color=ORANGE, size=13)
    )

    fig.update_xaxes(
        row=2, col=2, range=[-0.6, 25.6], title_text="历元",
        showticklabels=False, showgrid=False, zeroline=False
    )
    fig.update_yaxes(
        row=2, col=2, range=[0, 2.0], title_text="输出值",
        showticklabels=False, showgrid=False, zeroline=False
    )

    # ===================== 面板标题（锚定子图域，自动落在轴标题下方） =====================
    panel_title(
        fig,
        "x domain",
        "y domain",
        "<b>(a) 相关域&nbsp;&nbsp;峰位与两侧不对称度</b>"
    )
    panel_title(
        fig,
        "x2 domain",
        "y2 domain",
        "<b>(b) 眼图域&nbsp;&nbsp;开口与交叉点</b>"
    )
    panel_title(
        fig,
        "x3 domain",
        "y3 domain",
        "<b>(c) 时频域&nbsp;&nbsp;异常带宽与持续时间</b>"
    )
    panel_title(
        fig,
        "x4 domain",
        "y4 domain",
        "<b>(d) 跟踪域&nbsp;&nbsp;鉴别器输出偏离</b>"
    )

    # ============ 底部注释框 + 图题：负 paper 坐标 = 落到下边距里 ============
    fig.add_annotation(
        xref="paper", yref="paper", x=0.5, y=-0.175,
        text="特征定义示意，时频信息由同频带通道共享",
        showarrow=False, xanchor="center", yanchor="middle",
        font=dict(size=13, color="#1f4e79"),
        bgcolor="#e8f1fa", bordercolor="#5b8db8",
        borderwidth=1, borderpad=6
    )
    fig.add_annotation(
        xref="paper", yref="paper", x=0.5, y=-0.238,
        text="<b>图 3.3-1&nbsp;&nbsp;机载GNSS多域观测特征测量原理示意图</b>",
        showarrow=False, xanchor="center", yanchor="middle",
        font=dict(size=15)
    )

    # ============================== 整体布局 ==============================
    fig.update_layout(
        width=1000, height=950, autosize=False,  # 固定尺寸，防止浏览器拉伸
        template="plotly_white",
        font=dict(
            family="Microsoft YaHei, SimHei, Noto Sans CJK SC, "
                   "PingFang SC, sans-serif", size=12
        ),
        margin=dict(t=45, b=210, l=70, r=40),
        showlegend=False,
        paper_bgcolor="white", plot_bgcolor="white",
    )

    fig.show()
    fig.write_html("fig_3_3_1.html")
    fig.write_image("fig_3_3_1.png", scale=2)  # 导出 png 需先 pip install kaleido
