# -*- coding: utf-8 -*-
"""
介護福祉士養成課程 1年次留学生向け「生活支援技術（整容）」90分授業復習アプリ
Streamlit Community Cloud / GitHub 公開対応
"""

import html
import random
import re
import streamlit as st

from content_data import (
    COMMON_PRINCIPLES,
    FLASHCARDS,
    LESSON_PLAN_90MIN,
    QUIZ_QUESTIONS,
    TOPICS,
)

st.set_page_config(
    page_title="せいかつしえんぎじゅつ（せいよう）90ぷん ふくしゅうアプリ",
    page_icon="🫧",
    layout="wide",
)

RUBY_PATTERN = re.compile(r"\{([^|{}]+)\|([^|{}]+)\}")


def render_ruby(text: str, show_ruby: bool = True) -> str:
    """{漢字|よみ} 記法を HTML の <ruby> タグに変換する。"""
    escaped = html.escape(text)
    if show_ruby:
        return RUBY_PATTERN.sub(r"<ruby>\1<rt>\2</rt></ruby>", escaped)
    return RUBY_PATTERN.sub(r"\1", escaped)


def inject_css() -> None:
    st.markdown(
        """
        <style>
        .ruby-box, .ruby-text {
            line-height: 2.35;
            font-size: 1.06rem;
            color: #1F2933;
        }
        ruby {
            ruby-position: over;
            ruby-align: center;
            margin: 0 1px;
        }
        rt {
            font-size: 0.62em;
            color: #1E6B5A;
            font-weight: 600;
            letter-spacing: 0.02em;
        }
        .card {
            background-color: #FFFFFF;
            border: 1px solid #D5E5DF;
            border-left: 6px solid #2E7D6B;
            border-radius: 10px;
            padding: 16px 20px;
            margin-bottom: 14px;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
        }
        .point-card {
            background-color: #FFF9EE;
            border: 1px solid #F3DFB8;
            border-left: 6px solid #D97706;
            border-radius: 10px;
            padding: 16px 20px;
            margin-bottom: 14px;
        }
        .caution-card {
            background-color: #FEF2F2;
            border: 1px solid #FECACA;
            border-left: 6px solid #DC2626;
            border-radius: 10px;
            padding: 16px 20px;
            margin-bottom: 14px;
        }
        .flashcard {
            background: linear-gradient(135deg, #FFFFFF 0%, #F0F7F4 100%);
            border: 2px solid #2E7D6B;
            border-radius: 14px;
            padding: 28px 24px;
            text-align: center;
            margin: 12px 0 18px 0;
            box-shadow: 0 4px 12px rgba(46, 125, 107, 0.10);
        }
        .flashcard-term {
            font-size: 2.1rem;
            font-weight: 700;
            line-height: 2.3;
            color: #144D40;
        }
        .section-title {
            font-size: 1.45rem;
            font-weight: 700;
            line-height: 2.2;
            color: #144D40;
            border-bottom: 2px solid #2E7D6B;
            padding-bottom: 4px;
            margin: 12px 0 14px 0;
        }
        .sub-title {
            font-size: 1.15rem;
            font-weight: 700;
            line-height: 2.2;
            color: #1E6B5A;
            margin-top: 8px;
        }
        .option-card {
            background-color: #FFFFFF;
            border: 1px solid #D1D5DB;
            border-radius: 8px;
            padding: 10px 14px;
            margin-bottom: 8px;
            line-height: 2.2;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def init_session_state() -> None:
    if "completed_topics" not in st.session_state:
        st.session_state.completed_topics = set()
    if "card_index" not in st.session_state:
        st.session_state.card_index = 0
    if "card_order" not in st.session_state:
        st.session_state.card_order = list(range(len(FLASHCARDS)))
    if "show_card_meaning" not in st.session_state:
        st.session_state.show_card_meaning = True
    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}
    if "quiz_checked" not in st.session_state:
        st.session_state.quiz_checked = False


def render_html(text: str, show_ruby: bool, cls: str = "ruby-text") -> None:
    st.markdown(
        f'<div class="{cls}">{render_ruby(text, show_ruby)}</div>',
        unsafe_allow_html=True,
    )


def page_lesson_guide(show_ruby: bool) -> None:
    st.markdown(
        f'<div class="section-title">{render_ruby("90{分|ふん}{授業|じゅぎょう}の{復習|ふくしゅう}スケジュール", show_ruby)}</div>',
        unsafe_allow_html=True,
    )
    render_html(
        "{介護福祉士|かいごふくしし}{養成|ようせい}{課程|かてい} 1{年次|ねんじ}のみなさんへ。このアプリでは、90{分|ふん}の{授業|じゅぎょう}で「{生活|せいかつ}{支援|しえん}{技術|ぎじゅつ}：{整容|せいよう}」の8つのテーマを{順番|じゅんばん}に{復習|ふくしゅう}します。",
        show_ruby,
        "card ruby-text",
    )

    cols = st.columns(2)
    for idx, item in enumerate(LESSON_PLAN_90MIN):
        with cols[idx % 2]:
            html_block = (
                f'<div class="card ruby-text">'
                f'<div class="sub-title">ステップ {item["step"]}：{render_ruby(item["title"], show_ruby)}</div>'
                f'<div><strong>{render_ruby("{時間|じかん}の{目安|めやす}", show_ruby)}：</strong>{render_ruby(item["time"], show_ruby)}</div>'
                f'<div style="margin-top:6px;">{render_ruby(item["detail"], show_ruby)}</div>'
                f"</div>"
            )
            st.markdown(html_block, unsafe_allow_html=True)

    st.markdown(
        f'<div class="section-title">{render_ruby("すべての{介助|かいじょ}に{共通|きょうつう}する5つの{基本|きほん}", show_ruby)}</div>',
        unsafe_allow_html=True,
    )
    items_html = "".join(
        f"<li>{render_ruby(p, show_ruby)}</li>" for p in COMMON_PRINCIPLES
    )
    st.markdown(
        f'<div class="point-card ruby-text"><ol>{items_html}</ol></div>',
        unsafe_allow_html=True,
    )


def page_topics_review(show_ruby: bool) -> None:
    st.markdown(
        f'<div class="section-title">{render_ruby("8つのテーマ{別|べつ} {復習|ふくしゅう}", show_ruby)}</div>',
        unsafe_allow_html=True,
    )
    topic_labels = [t["label_plain"] for t in TOPICS]
    selected_label = st.selectbox(
        "ふくしゅう する テーマ を えらんで ください",
        topic_labels,
        index=0,
    )
    topic = next(t for t in TOPICS if t["label_plain"] == selected_label)

    st.markdown(
        f'<div class="sub-title" style="font-size:1.35rem;">{render_ruby(topic["title"], show_ruby)}</div>',
        unsafe_allow_html=True,
    )

    points_html = "".join(
        f"<li>{render_ruby(pt, show_ruby)}</li>" for pt in topic["points"]
    )
    st.markdown(
        f'<div class="point-card ruby-text">'
        f'<strong>{render_ruby("{介助|かいじょ}のポイント", show_ruby)}</strong>'
        f"<ol>{points_html}</ol></div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="card ruby-text">'
        f'<strong>{render_ruby("{目的|もくてき}・{意義|いぎ}", show_ruby)}</strong><br>'
        f'{render_ruby(topic["purpose"], show_ruby)}</div>',
        unsafe_allow_html=True,
    )

    steps_html = "".join(
        f"<li>{render_ruby(step, show_ruby)}</li>" for step in topic["steps"]
    )
    st.markdown(
        f'<div class="card ruby-text">'
        f'<strong>{render_ruby("{介助|かいじょ}{手順|てじゅん}と{留意点|りゅういてん}", show_ruby)}</strong>'
        f"<ol>{steps_html}</ol></div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="caution-card ruby-text">'
        f'<strong>{render_ruby("{特|とく}に{注意|ちゅうい}すること・{医療職|いりょうしょく}との{連携|れんけい}", show_ruby)}</strong><br>'
        f'{render_ruby(topic["caution"], show_ruby)}</div>',
        unsafe_allow_html=True,
    )

    is_done = topic["id"] in st.session_state.completed_topics
    col1, col2 = st.columns([1, 3])
    with col1:
        btn_label = (
            "✅ ふくしゅう かんりょう ずみ"
            if is_done
            else "⬜ このテーマを かんりょう にする"
        )
        if st.button(btn_label, key=f"done_{topic['id']}"):
            if is_done:
                st.session_state.completed_topics.remove(topic["id"])
            else:
                st.session_state.completed_topics.add(topic["id"])
            st.rerun()


def page_flashcards(show_ruby: bool) -> None:
    st.markdown(
        f'<div class="section-title">{render_ruby("{重要|じゅうよう}{漢字|かんじ}・{専門|せんもん}{用語|ようご}カード", show_ruby)}</div>',
        unsafe_allow_html=True,
    )
    render_html(
        "{音読|おんよ}み・{訓読|くんよ}みと{意味|いみ}を{確認|かくにん}しましょう。{全部|ぜんぶ}で20{枚|まい}あります。",
        show_ruby,
    )

    col_ctrl1, col_ctrl2, col_ctrl3, col_ctrl4 = st.columns(4)
    total = len(st.session_state.card_order)
    idx = st.session_state.card_index % total
    card = FLASHCARDS[st.session_state.card_order[idx]]

    with col_ctrl1:
        if st.button("◀ まえの カード"):
            st.session_state.card_index = (idx - 1) % total
            st.rerun()
    with col_ctrl2:
        if st.button("つぎの カード ▶"):
            st.session_state.card_index = (idx + 1) % total
            st.rerun()
    with col_ctrl3:
        if st.button("🔀 シャッフル"):
            random.shuffle(st.session_state.card_order)
            st.session_state.card_index = 0
            st.rerun()
    with col_ctrl4:
        toggle_label = (
            "🙈 いみ を かくす"
            if st.session_state.show_card_meaning
            else "👁️ いみ を みる"
        )
        if st.button(toggle_label):
            st.session_state.show_card_meaning = not st.session_state.show_card_meaning
            st.rerun()

    st.caption(f"カード: {idx + 1} / {total}")

    meaning_block = ""
    if st.session_state.show_card_meaning:
        meaning_block = (
            f'<hr style="border:none;border-top:1px dashed #9CA3AF;margin:16px 0;">'
            f'<div class="ruby-text"><strong>{render_ruby("{読|よ}み{方|かた}", show_ruby)}：</strong>{html.escape(card["reading"])}</div>'
            f'<div class="ruby-text"><strong>{render_ruby("{音読|おんよ}み・{訓読|くんよ}み", show_ruby)}：</strong>{render_ruby(card["onyomi_kunyomi"], show_ruby)}</div>'
            f'<div class="ruby-text" style="margin-top:8px;"><strong>{render_ruby("{意味|いみ}", show_ruby)}：</strong>{render_ruby(card["meaning"], show_ruby)}</div>'
            f'<div class="ruby-text" style="margin-top:6px;color:#4B5563;"><strong>{render_ruby("{関連|かんれん}テーマ", show_ruby)}：</strong>{render_ruby(card["topic"], show_ruby)}</div>'
        )

    st.markdown(
        f'<div class="flashcard">'
        f'<div class="flashcard-term">{render_ruby(card["term"], show_ruby)}</div>'
        f"{meaning_block}</div>",
        unsafe_allow_html=True,
    )


def page_quiz(show_ruby: bool) -> None:
    st.markdown(
        f'<div class="section-title">{render_ruby("{確認|かくにん}クイズ（4{択|たく}テスト）", show_ruby)}</div>',
        unsafe_allow_html=True,
    )

    filter_choices = ["ぜんぶ (16もん)"] + [t["label_plain"] for t in TOPICS]
    selected_filter = st.selectbox(
        "しゅつだい はんい を えらんで ください",
        filter_choices,
    )

    if selected_filter == "ぜんぶ (16もん)":
        questions = list(enumerate(QUIZ_QUESTIONS))
    else:
        questions = [
            (i, q)
            for i, q in enumerate(QUIZ_QUESTIONS)
            if q["topic_label"] == selected_filter
        ]

    for q_idx, q in questions:
        st.markdown(
            f'<div class="card ruby-text">'
            f'<strong>{render_ruby(f"{{問題|もんだい}} {q_idx + 1}", show_ruby)}</strong>'
            f'<div style="margin-top:6px;">{render_ruby(q["question"], show_ruby)}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )

        for key in ["A", "B", "C", "D"]:
            st.markdown(
                f'<div class="option-card ruby-text"><strong>{key}.</strong> {render_ruby(q["options"][key], show_ruby)}</div>',
                unsafe_allow_html=True,
            )

        choice = st.radio(
            f"もんだい {q_idx + 1} の こたえ",
            ["A", "B", "C", "D"],
            index=None,
            horizontal=True,
            key=f"radio_{q_idx}",
        )
        if choice is not None:
            st.session_state.quiz_answers[q_idx] = choice

        if st.session_state.quiz_checked:
            user_ans = st.session_state.quiz_answers.get(q_idx)
            correct_ans = q["answer"]
            if user_ans == correct_ans:
                st.markdown(
                    f'<div class="point-card ruby-text" style="border-left-color:#16A34A;background:#F0FDF4;">'
                    f'<strong>⭕ {render_ruby("{正解|せいかい}！", show_ruby)}（{correct_ans}）</strong><br>'
                    f'{render_ruby(q["explanation"], show_ruby)}</div>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f'<div class="caution-card ruby-text">'
                    f'<strong>❌ {render_ruby("{不正解|ふせいかい}", show_ruby)}（{render_ruby("{正解|せいかい}", show_ruby)}：{correct_ans}）</strong><br>'
                    f'{render_ruby(q["explanation"], show_ruby)}</div>',
                    unsafe_allow_html=True,
                )

    col_b1, col_b2 = st.columns(2)
    with col_b1:
        if st.button("✅ こたえあわせ を する"):
            st.session_state.quiz_checked = True
            st.rerun()
    with col_b2:
        if st.button("🔄 クイズ を リセット"):
            st.session_state.quiz_answers = {}
            st.session_state.quiz_checked = False
            st.rerun()

    if st.session_state.quiz_checked:
        correct_count = sum(
            1
            for q_idx, q in questions
            if st.session_state.quiz_answers.get(q_idx) == q["answer"]
        )
        total_q = len(questions)
        rate = int((correct_count / total_q) * 100) if total_q else 0
        st.markdown(
            f'<div class="card ruby-text">'
            f'<strong>{render_ruby("{結果|けっか}", show_ruby)}：</strong> {correct_count} / {total_q} （{rate}%）'
            f"</div>",
            unsafe_allow_html=True,
        )


def main() -> None:
    inject_css()
    init_session_state()

    with st.sidebar:
        st.markdown("## 🫧 せいよう ふくしゅう")
        show_ruby = st.toggle("ふりがな を ひょうじ する", value=True)
        mode = st.radio(
            "メニュー を えらぶ",
            [
                "1. 90ぷん じゅぎょう ガイド",
                "2. 8つの テーマ ふくしゅう",
                "3. かんじ・ようご カード",
                "4. かくにん クイズ",
            ],
        )

        done_count = len(st.session_state.completed_topics)
        st.markdown("---")
        st.write(f"テーマ たっせい: {done_count} / {len(TOPICS)}")
        st.progress(done_count / len(TOPICS))

    st.markdown(
        f'<div style="font-size:1.8rem;font-weight:800;line-height:2.2;color:#144D40;">'
        f'{render_ruby("{生活|せいかつ}{支援|しえん}{技術|ぎじゅつ}「{整容|せいよう}」90{分|ふん}{復習|ふくしゅう}アプリ", show_ruby)}'
        f"</div>",
        unsafe_allow_html=True,
    )

    if mode == "1. 90ぷん じゅぎょう ガイド":
        page_lesson_guide(show_ruby)
    elif mode == "2. 8つの テーマ ふくしゅう":
        page_topics_review(show_ruby)
    elif mode == "3. かんじ・ようご カード":
        page_flashcards(show_ruby)
    else:
        page_quiz(show_ruby)


if __name__ == "__main__":
    main()
