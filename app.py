import streamlit as st
import random


st.set_page_config(
page_title="黒歴史メーカー",
page_icon="💀"
)


# タイトル
st.title("💀 黒歴史メーカー 💀")

st.write(
"あなたの黒歴史を入力すると、"
"AI風に診断します😂"
)

st.divider()


# 入力
nickname = st.text_input(
"ニックネーム（任意）"
)

history = st.text_area(
"黒歴史エピソード",
placeholder="例：中学生の頃、前髪を毎朝30分セットしていました..."
)



# 診断データ
levels = [
"★★☆☆☆ かわいい黒歴史",
"★★★☆☆ 青春黒歴史",
"★★★★☆ なかなか強い黒歴史",
"★★★★★ 伝説級黒歴史"
]

comments = [
"当時は本気だったからこそ生まれた思い出ですね😂",
"今では笑えるけど、それも成長の証です！",
"その経験が今のあなたの個性になっています✨",
"黒歴史がある人ほど人生経験が豊富です！"
]

advice = [
"未来の自分から見ると大切な青春です。",
"恥ずかしい経験もあなたの魅力の一部です。",
"封印せず、笑える思い出に変えていきましょう。"
]



# ボタン
if st.button("💀 黒歴史診断スタート！"):
    if history == "":
        st.warning(
"黒歴史を書いてください😂"
)

else:
    st.success(
"診断完了！🎉"
)

st.subheader("💀 診断結果")

if nickname:
    st.write(
f"{nickname}さんの結果"
)

st.write(
random.choice(levels)
)

st.write(
"📖 分析："
)

st.write(history)

st.write(
"🤖 AIコメント："
)

st.write(
random.choice(comments)
)

st.write(
"🌱 アドバイス："
)

st.write(
random.choice(advice)
)
