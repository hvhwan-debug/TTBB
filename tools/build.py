#!/usr/bin/env python3
"""Builds every page of the For Little Hearts Fund site (EN + VI in one file each).

Run from the repo root:  python3 tools/build.py
Edit the text here, not in the generated .html files.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://vinhungtraitimbebong.info/"
PHONE_SHOW, PHONE_TEL = "", ""  # left blank on purpose; fill both in to show a phone number
EMAIL = "lienhe@vinhungtraitimbebong.info"
DEFAULT_LANG = "en"  # "vi" or "en": the language the site opens in (visitors can switch)


def T(en, vi):
    return f'<span class="en">{en}</span><span class="vi" lang="vi">{vi}</span>'


def E(tag, en, vi, attrs=""):
    return f"<{tag}{' ' + attrs if attrs else ''}>{T(en, vi)}</{tag}>"


def ico(body):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')


ICON = {
    "screen": ico('<path d="M6 3v6a4 4 0 0 0 8 0V3M4.5 3H7M13 3h2.5M10 13v3a4.5 4.5 0 0 0 9 0v-1.5"/><circle cx="19" cy="12.5" r="2"/>'),
    "family": ico('<path d="M3 11.5 12 4l9 7.5M5.5 10v9.5h13V10"/><path d="M12 17.2c-2-1.3-3-2.4-3-3.6a1.6 1.6 0 0 1 3-.8 1.6 1.6 0 0 1 3 .8c0 1.2-1 2.3-3 3.6z"/>'),
    "link": ico('<circle cx="9" cy="12" r="5"/><circle cx="15" cy="12" r="5"/>'),
    "voice": ico('<path d="M4 10v4h3l7 4V6l-7 4H4zM17 9.5a3.5 3.5 0 0 1 0 5M8 14.5l1 4.5h2.5"/>'),
    "shield": ico('<path d="M12 3l7.5 3v5.5c0 4.6-3.1 8-7.5 9.5-4.4-1.5-7.5-4.9-7.5-9.5V6L12 3z"/><path d="M8.8 12.2l2.3 2.3 4.2-4.6"/>'),
    "doc": ico('<path d="M7 3h7l4 4v14H7V3zM14 3v4h4M9.8 12h5.4M9.8 15.5h5.4"/>'),
    "eye": ico('<path d="M2.5 12s3.5-6.5 9.5-6.5S21.5 12 21.5 12s-3.5 6.5-9.5 6.5S2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>'),
    "target": ico('<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r=".8"/>'),
    "pin": ico('<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>'),
    "phone": ico('<path d="M6.5 3.5h3l1.5 4-2 1.5a11 11 0 0 0 6 6l1.5-2 4 1.5v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/>'),
    "mail": ico('<rect x="3" y="5.5" width="18" height="13" rx="1.5"/><path d="M3.5 7l8.5 6.5L20.5 7"/>'),
    "globe": ico('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.6 2.5 14.4 0 17M12 3.5c-2.5 2.6-2.5 14.4 0 17"/>'),
}
HEART = "M20 33C6 24 1 15 6 8c4-6 12-5 14 2 2-7 10-8 14-2 5 7 0 16-14 25z"

NAV = [
    ("gioi-thieu.html", "About", "Giới thiệu"),
    ("chuong-trinh.html", "Programme", "Chương trình"),
    ("hoat-dong.html", "Activities", "Hoạt động"),
    ("kien-thuc.html", "Heart health", "Kiến thức tim mạch"),
    ("minh-bach.html", "Transparency", "Minh bạch"),
    ("lien-he.html", "Contact", "Liên hệ"),
]


def rows(items, numbered=False):
    out = ['<ol class="rows">' if numbered else '<ul class="rows">']
    for i, it in enumerate(items, 1):
        mark = f'<span class="num">{i:02d}</span>' if numbered else f'<span class="ico">{ICON[it[0]]}</span>'
        en_h, vi_h, en_p, vi_p = it[-4:]
        out.append(f"<li>{mark}<div>{E('h3', en_h, vi_h)}{E('p', en_p, vi_p)}</div></li>")
    out.append("</ol>" if numbered else "</ul>")
    return "".join(out)


KICK = {"What the Fund does": ("Activities", "Hoạt động"), "From first contact to the operating room": ("Programme", "Chương trình"),
        "Signs a child's heart may need checking": ("Heart health", "Kiến thức tim mạch"), "Our story": ("About", "Giới thiệu"), "Mission": ("Mission", "Sứ mệnh"),
        "Why this programme exists": ("Background", "Bối cảnh"), "How support works": ("Process", "Quy trình"), "How resources are used": ("Principles", "Nguyên tắc"),
        "Four lines of work": ("Activities", "Hoạt động"), "Who we work with": ("Partners", "Đồng hành"), "What it is": ("Overview", "Tổng quan"),
        "Signs to watch for": ("Signs", "Dấu hiệu"), "What parents can do": ("Guide", "Hướng dẫn"), "Four commitments": ("Commitments", "Cam kết"), "Common questions": ("FAQ", "Hỏi đáp")}


def split(h_en, h_vi, p_en, p_vi, body, cls="", extra=""):
    return f"""
  <section class="section {cls}">
    <div class="wrap split">
      <div class="lead-col">
        {E('p', *KICK[h_en], 'class="kicker"') if h_en in KICK else ''}
        {E('h2', h_en, h_vi)}
        <div class="rule"></div>
        {E('p', p_en, p_vi)}
        {extra}
      </div>
      <div>{body}</div>
    </div>
  </section>"""


def page_hero(crumb_en, crumb_vi, h_en, h_vi, p_en, p_vi):
    return f"""
  <section class="page-hero">
    <div class="wrap">
      <p class="crumbs"><a href="index.html">{T('Home', 'Trang chủ')}</a> &nbsp;/&nbsp; {T(crumb_en, crumb_vi)}</p>
      {E('h1', h_en, h_vi)}
      {E('p', p_en, p_vi)}
    </div>
  </section>"""


CTA = f"""
  <section class="section band-dark">
    <div class="wrap cta">
      <div>
        {E('h2', 'Do you know a child who needs heart care?', 'Bạn biết một em nhỏ cần được chăm sóc tim?')}
        {E('p', 'Tell us about the child. The Fund will listen and guide the family to the right next step.',
           'Hãy cho Quỹ biết về trường hợp của em. Quỹ sẽ lắng nghe và hướng dẫn gia đình bước tiếp theo phù hợp.')}
      </div>
      <a class="btn btn-gold" href="lien-he.html">{T('Contact the Fund', 'Liên hệ với Quỹ')}</a>
    </div>
  </section>"""


DESC_VI = {
    "index.html": "Quỹ Vì những trái tim bé bỏng là tổ chức từ thiện phi lợi nhuận, thành lập theo Quyết định 315/UBND, hỗ trợ phẫu thuật tim bẩm sinh cho trẻ em có hoàn cảnh khó khăn tại tỉnh QN.",
    "gioi-thieu.html": "Giới thiệu Quỹ Vì những trái tim bé bỏng, tổ chức từ thiện phi lợi nhuận tại QN, thành lập theo Quyết định 315/UBND.",
    "chuong-trinh.html": "Chương trình hỗ trợ phẫu thuật tim bẩm sinh cho trẻ em có hoàn cảnh khó khăn tỉnh QN của Quỹ Vì những trái tim bé bỏng.",
    "hoat-dong.html": "Các hoạt động của Quỹ Vì những trái tim bé bỏng: khám sàng lọc, đồng hành gia đình bệnh nhi, kết nối y tế và truyền thông cộng đồng.",
    "kien-thuc.html": "Hướng dẫn ngắn cho cha mẹ: bệnh tim bẩm sinh là gì, dấu hiệu cần chú ý ở trẻ và khi nào nên đưa trẻ đi khám.",
    "minh-bach.html": "Minh bạch và trách nhiệm giải trình của Quỹ Vì những trái tim bé bỏng theo quy định pháp luật Việt Nam.",
    "lien-he.html": "Thông tin liên hệ của Quỹ Vì những trái tim bé bỏng tại QN.",
    "404.html": "Không tìm thấy trang.",
}


def layout(fname, title_en, title_vi, desc_en, main, cta=True):
    title_main = title_vi if DEFAULT_LANG == "vi" else title_en
    desc_en = DESC_VI[fname] if DEFAULT_LANG == "vi" else desc_en
    url = SITE + ("" if fname == "index.html" else fname)
    nav = "".join(
        f'<a href="{h}"{" class=\"btn btn-wine nav-cta\"" if h == "lien-he.html" else ""}{" aria-current=\"page\"" if h == fname else ""}>{T(en, vi)}</a>' for h, en, vi in NAV)
    foot_links = "".join(f'<li><a href="{h}">{T(en, vi)}</a></li>' for h, en, vi in NAV)
    return f"""<!DOCTYPE html>
<html lang="{DEFAULT_LANG}" data-lang="{DEFAULT_LANG}" data-title-en="{title_en}" data-title-vi="{title_vi}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_en if DEFAULT_LANG == 'en' else title_vi}</title>
<meta name="description" content="{desc_en}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1D3557">
<meta property="og:type" content="website">
<meta property="og:site_name" content="For Little Hearts Fund">
<meta property="og:title" content="{title_main}">
<meta property="og:locale" content="{'vi_VN' if DEFAULT_LANG == 'vi' else 'en_US'}">
<meta property="og:description" content="{desc_en}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Crect width='40' height='40' rx='8' fill='%23E63946'/%3E%3Cpath transform='translate(0 2)' d='{HEART.replace(' ', '%20')}' fill='%23FFFFFF'/%3E%3C/svg%3E">
<script>try{{var l=localStorage.getItem('ttbb-lang');if(l==='vi'||l==='en'){{document.documentElement.setAttribute('data-lang',l);document.documentElement.lang=l}}}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v=5">
<!-- Google Analytics (GA4): replace G-XXXXXXXXXX with the real Measurement ID, then remove this comment wrapper.
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-XXXXXXXXXX');</script>
-->
</head>
<body>
<a class="skip-link" href="#main">{T('Skip to main content', 'Đến nội dung chính')}</a>
<div class="topbar"><div class="wrap topbar-inner">
  <span><i class="dot"></i>{T('Non-profit charitable fund · Decision No. 315/UBND', 'Quỹ từ thiện phi lợi nhuận · Quyết định số 315/UBND')}</span>
  <span class="topbar-right">{f'<a href="tel:{PHONE_TEL}">{ICON["phone"]}{PHONE_SHOW}</a>' if PHONE_SHOW else ''}<a href="mailto:{EMAIL}">{ICON['mail']}{EMAIL}</a></span>
</div></div>
<header class="site-header">
  <div class="wrap header-inner">
    <a href="index.html" class="brand">
      <span class="brand-mark"><svg viewBox="0 0 40 36" width="24" height="22" aria-hidden="true"><path d="{HEART}" fill="#fff"/><path d="M8 18h8l2.5-5 3.5 10 2.5-5h7.5" fill="none" stroke="#E63946" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      <span class="brand-text">{T('For Little Hearts Fund', 'Vì Những Trái Tim Bé Bỏng')}<small>vinhungtraitimbebong.info</small></span>
    </a>
    <button class="nav-toggle" id="navToggle" aria-expanded="false" aria-controls="primaryNav" aria-label="Menu"><span></span><span></span><span></span></button>
    <nav class="primary-nav" id="primaryNav">
      {nav}
      <button class="lang-btn" id="langBtn" type="button">{ICON['globe']}<b>{"Tiếng Việt" if DEFAULT_LANG == "en" else "English"}</b></button>
    </nav>
  </div>
</header>
<main id="main">{main}{CTA if cta else ''}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <p class="footer-brand">{T('For Little Hearts Fund', 'Quỹ “Vì những trái tim bé bỏng”')}</p>
        <p>{T('Vietnamese name: <span lang="vi">Quỹ “Vì những trái tim bé bỏng”</span>', 'Tên tiếng Anh: For Little Hearts Fund')}</p>
        <p>{T('A non-profit charitable organisation established under Decision No. 315/UBND.', 'Tổ chức từ thiện phi lợi nhuận, thành lập theo Quyết định số 315/UBND.')}</p>
      </div>
      <div>
        <h4>{T('Explore', 'Khám phá')}</h4>
        <ul class="footer-links">{foot_links}</ul>
      </div>
      <div>
        <h4>{T('Contact', 'Liên hệ')}</h4>
        <p>{T('Song Tra, Tran Phu Ward, QN City', 'Sông Trà, phường Trần Phú, TP QN')}</p>
        {f'<p><a href="tel:{PHONE_TEL}">{PHONE_SHOW}</a></p>' if PHONE_SHOW else ''}
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> {T('For Little Hearts Fund', 'Quỹ “Vì những trái tim bé bỏng”')}</span>
      <span>{T('This website shares information about the Fund. It does not collect donations online.', 'Website giới thiệu thông tin về Quỹ, không nhận đóng góp trực tuyến.')}</span>
    </div>
  </div>
</footer>
<script src="js/main.js?v=5"></script>
</body>
</html>
"""


ACTIVITIES = [
    ("screen", "Congenital heart screening", "Khám sàng lọc tim bẩm sinh",
     "Working with health facilities to organise check-ups that find heart defects early in children from disadvantaged areas of QN province.",
     "Phối hợp với các cơ sở y tế tổ chức khám, sàng lọc để phát hiện sớm dị tật tim ở trẻ em vùng khó khăn của tỉnh QN."),
    ("family", "Standing beside families", "Đồng hành cùng gia đình bệnh nhi",
     "Guiding the families of children with congenital heart disease to the right hospitals and surgery programmes.",
     "Hướng dẫn, kết nối gia đình trẻ mắc tim bẩm sinh với bệnh viện và chương trình phẫu thuật phù hợp."),
    ("link", "Medical and humanitarian partnerships", "Kết nối y tế và nhân đạo",
     "Linking hospitals and humanitarian organisations in Vietnam and abroad with the children who need them.",
     "Làm cầu nối giữa bệnh viện, tổ chức nhân đạo trong và ngoài nước với những em nhỏ đang cần giúp đỡ."),
    ("voice", "Raising awareness", "Truyền thông cộng đồng",
     "Sharing knowledge and children's stories so more parents recognise congenital heart disease in time.",
     "Chia sẻ kiến thức và câu chuyện của các em để nhiều phụ huynh nhận biết bệnh tim bẩm sinh kịp thời."),
]
STEPS = [
    ("The family reaches out", "Gia đình liên hệ với Quỹ",
     "A parent, a teacher, a health worker or a neighbour tells the Fund about a child with a suspected or diagnosed heart defect.",
     "Phụ huynh, thầy cô, cán bộ y tế hoặc người quen báo cho Quỹ về em nhỏ nghi ngờ hoặc đã được chẩn đoán dị tật tim."),
    ("The Fund reviews the case", "Quỹ xem xét trường hợp",
     "The Fund looks at the child's medical records and the family's circumstances, in line with its charter.",
     "Quỹ xem hồ sơ bệnh án của em và hoàn cảnh gia đình, theo đúng Điều lệ hoạt động."),
    ("Connecting with hospitals and partners", "Kết nối bệnh viện và đối tác",
     "The Fund works with hospitals and humanitarian partners to find a suitable route to surgery.",
     "Quỹ làm việc với bệnh viện và các đối tác nhân đạo để tìm phương án phẫu thuật phù hợp cho em."),
    ("Support for the operation", "Hỗ trợ chi phí phẫu thuật",
     "Support goes to the right child for the right purpose, and is recorded and reported as the law requires.",
     "Khoản hỗ trợ đến đúng em, đúng mục đích, được ghi nhận và báo cáo theo quy định pháp luật."),
]
PRINCIPLES = [
    ("shield", "Clear legal status", "Tư cách pháp nhân rõ ràng",
     "The Fund has its own legal status, official seal and bank account, and operates under an approved charter.",
     "Quỹ có tư cách pháp nhân, con dấu và tài khoản riêng, hoạt động theo Điều lệ đã được công nhận."),
    ("doc", "Regular reporting", "Báo cáo định kỳ",
     "Each year the Fund submits organisational, activity and financial reports as required by law.",
     "Hằng năm Quỹ nộp báo cáo về tổ chức, hoạt động và tài chính theo quy định pháp luật."),
    ("eye", "Inspection and oversight", "Thanh tra và giám sát",
     "The Fund is subject to inspection by the competent state authorities and oversight by its Supervisory Board.",
     "Quỹ chịu sự thanh tra, kiểm tra của cơ quan nhà nước có thẩm quyền và sự giám sát của Ban Kiểm soát Quỹ."),
    ("target", "Resources used as intended", "Sử dụng đúng mục đích",
     "All money and assets must be used for their intended purpose and beneficiaries, economically and effectively.",
     "Mọi khoản tiền, tài sản phải được dùng đúng mục đích, đúng đối tượng, tiết kiệm và hiệu quả."),
]

# ---------------- Home ----------------
home = f"""
  <section class="hero">
    <div class="blob b1"></div><div class="blob b2"></div>
    <div class="wrap hero-inner">
      <div>
        <p class="pill"><svg class="beat" viewBox="0 0 40 36" width="16" height="14" aria-hidden="true"><path d="{HEART}" fill="currentColor"/></svg>{T('For children born with heart defects in QN', 'Vì trẻ em mắc tim bẩm sinh tại QN')}</p>
        <h1>{T('Every little heart deserves <em>a healthy beat</em>', 'Mỗi trái tim bé bỏng đều xứng đáng <em>đập khỏe mạnh</em>')}</h1>
        {E('p', 'For Little Hearts Fund supports congenital heart surgery for disadvantaged children in QN province, Vietnam. We are a licensed, non-profit charitable organisation.',
           'Quỹ “Vì những trái tim bé bỏng” hỗ trợ phẫu thuật tim bẩm sinh cho trẻ em có hoàn cảnh khó khăn tại tỉnh QN. Quỹ là tổ chức từ thiện phi lợi nhuận, hoạt động theo giấy phép.', 'class="hero-lede"')}
        <div class="hero-actions">
          <a href="gioi-thieu.html" class="btn btn-gold">{T('About the Fund', 'Tìm hiểu về Quỹ')}</a>
          <a href="chuong-trinh.html" class="btn btn-line">{T('How support works', 'Quỹ hỗ trợ như thế nào')}</a>
        </div>
      </div>
      <div class="hero-card" aria-hidden="true">
        <div class="hero-pic">
          <svg viewBox="0 0 400 300">
            <defs><linearGradient id="hg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E63946"/><stop offset="1" stop-color="#E76F51"/></linearGradient></defs>
            <circle cx="200" cy="150" r="128" fill="#fff" opacity=".55"/><circle cx="200" cy="150" r="96" fill="#fff" opacity=".7"/>
            <path class="beat" d="M200 232c-70-46-108-87-98-128 9-33 49-42 73-19 11 10 19 23 25 35 6-12 14-25 25-35 24-23 64-14 73 19 10 41-28 82-98 128z" fill="url(#hg)"/>
            <path d="M130 152h40l10-20 16 48 18-70 16 58 9-16h32" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </div>
        <div class="hero-strip">
          <span class="ico-sq"><svg class="beat" viewBox="0 0 40 36" width="20" height="18"><path d="{HEART}" fill="currentColor"/></svg></span>
          <span class="strip-text"><small>{T('Found early, treated in time', 'Phát hiện sớm, điều trị kịp thời')}</small><b>{T('A healthy heartbeat for every child', 'Nhịp tim khỏe cho mỗi em nhỏ')}</b></span>
          <svg class="ecg" viewBox="0 0 120 40" fill="none"><path class="pulse" d="M0 20H25l7-12 8 26 8-30 8 24 6-8h58" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </div>
      </div>
    </div>
  </section>

  <section class="facts">
    <div class="wrap facts-grid">
      <div class="fact"><span class="ico">{ICON['screen']}</span><div><strong>{T('About 1 in 100', 'Khoảng 1/100')}</strong>{T('babies worldwide is born with a congenital heart defect.', 'trẻ sinh ra trên thế giới mắc dị tật tim bẩm sinh.')}<span class="src">{T('Estimate widely cited in medical literature', 'Ước tính thường được dẫn trong y văn')}</span></div></div>
      <div class="fact"><span class="ico">{ICON['shield']}</span><div><strong>{T('Non-profit', 'Phi lợi nhuận')}</strong>{T('A charitable fund with its own legal status, established under Decision No. 315/UBND.', 'Quỹ từ thiện có tư cách pháp nhân, thành lập theo Quyết định số 315/UBND.')}</div></div>
      <div class="fact"><span class="ico">{ICON['pin']}</span><div><strong>{T('QN province', 'Tỉnh QN')}</strong>{T('Our focus is children from disadvantaged families across the province.', 'Quỹ tập trung vào trẻ em có hoàn cảnh khó khăn trên địa bàn tỉnh.')}</div></div>
    </div>
  </section>
""" + split(
    "What the Fund does", "Quỹ làm những gì",
    "Four lines of work, all serving one aim: a child with a heart defect reaches surgery in time.",
    "Bốn mảng hoạt động, cùng một mục tiêu: em nhỏ mắc tim bẩm sinh được phẫu thuật kịp thời.",
    rows(ACTIVITIES),
    extra=f'<a class="arrow-link" href="hoat-dong.html">{T("See our activities", "Xem các hoạt động")}</a>',
) + split(
    "From first contact to the operating room", "Từ lần liên hệ đầu tiên đến ca phẫu thuật",
    "How the Fund accompanies a child and their family, step by step.",
    "Quỹ đồng hành cùng em nhỏ và gia đình qua từng bước.",
    rows(STEPS, numbered=True), cls="alt",
    extra=f'<a class="arrow-link" href="chuong-trinh.html">{T("About the programme", "Về chương trình")}</a>',
) + split(
    "Signs a child's heart may need checking", "Dấu hiệu cho thấy trẻ cần được khám tim",
    "Many heart defects can be treated well when they are found early. Parents are often the first to notice.",
    "Nhiều dị tật tim điều trị tốt nếu được phát hiện sớm. Cha mẹ thường là người nhận ra đầu tiên.",
    f"""<ul class="checks">
      {E('li', 'Fast or laboured breathing, even at rest', 'Thở nhanh, thở gắng sức ngay cả khi nằm yên')}
      {E('li', 'Bluish lips, tongue or fingertips', 'Môi, lưỡi hoặc đầu ngón tay tím tái')}
      {E('li', 'Poor feeding, sweating or tiring quickly while feeding', 'Bú kém, vã mồ hôi hoặc nhanh mệt khi bú')}
      {E('li', 'Slow weight gain and frequent chest infections', 'Chậm tăng cân, hay viêm phổi tái đi tái lại')}
    </ul>
    <a class="arrow-link" href="kien-thuc.html">{T('Read the full guide', 'Đọc hướng dẫn đầy đủ')}</a>""",
) + f"""
  <section class="section band-dark">
    <div class="wrap split">
      <div class="lead-col">
        {E('p', 'Transparency', 'Minh bạch', 'class="kicker"')}
        {E('h2', 'Transparency is part of the work', 'Minh bạch là một phần của công việc')}
        <div class="rule"></div>
        {E('p', 'The Fund operates under an approved charter and Vietnamese law on social and charitable funds.', 'Quỹ hoạt động theo Điều lệ đã được công nhận và quy định pháp luật về quỹ xã hội, quỹ từ thiện.')}
        <a class="arrow-link" href="minh-bach.html">{T('How we are accountable', 'Trách nhiệm giải trình của Quỹ')}</a>
      </div>
      <div>{rows(PRINCIPLES)}</div>
    </div>
  </section>
  <section class="section">
    <div class="wrap cta">
      <div>
        {E('h2', 'Do you know a child who needs heart care?', 'Bạn biết một em nhỏ cần được chăm sóc tim?')}
        <p style="color:var(--ink-soft);margin:12px 0 0">{T('Tell us about the child. The Fund will listen and guide the family to the right next step.', 'Hãy cho Quỹ biết về trường hợp của em. Quỹ sẽ lắng nghe và hướng dẫn gia đình bước tiếp theo phù hợp.')}</p>
      </div>
      <a class="btn btn-wine" href="lien-he.html">{T('Contact the Fund', 'Liên hệ với Quỹ')}</a>
    </div>
  </section>"""

# ---------------- About ----------------
about = page_hero("About", "Giới thiệu", "About the Fund", "Giới thiệu về Quỹ",
                  "Born from the kindness of people in QN who love literature and children.",
                  "Ra đời từ tấm lòng của những người yêu văn chương và yêu trẻ thơ ở QN.") + split(
    "Our story", "Câu chuyện của Quỹ",
    "A group of writers and artists decided that no child should miss heart surgery because of poverty.",
    "Một nhóm văn nghệ sĩ tin rằng không em nhỏ nào phải lỡ ca mổ tim chỉ vì nhà nghèo.",
    f"""<div class="prose">
      {E('p', 'For Little Hearts Fund (Vietnamese: <span lang="vi">Quỹ “Vì những trái tim bé bỏng”</span>) was founded by members of the QN Provincial Association of Literature and Arts. Its establishment licence and charter were approved under <strong>Decision No. 315/UBND</strong>.',
         'Quỹ “Vì những trái tim bé bỏng” (tên tiếng Anh: For Little Hearts Fund) do một số hội viên Hội Văn học Nghệ thuật tỉnh QN sáng lập. Quỹ được cấp Giấy phép thành lập và công nhận Điều lệ theo <strong>Quyết định số 315/UBND</strong>.')}
      {E('p', 'The Fund is a charitable, non-governmental and non-profit organisation with its own legal status, official seal and bank account.',
         'Quỹ là tổ chức từ thiện, phi chính phủ, phi lợi nhuận, có tư cách pháp nhân, con dấu và tài khoản riêng.')}
      {E('p', 'It works with agencies, organisations, individuals and humanitarian groups in Vietnam and abroad to support congenital heart surgery for disadvantaged children across QN province.',
         'Quỹ phối hợp với các cơ quan, tổ chức, cá nhân và tổ chức nhân đạo trong và ngoài nước để hỗ trợ phẫu thuật tim bẩm sinh cho trẻ em có hoàn cảnh khó khăn trên địa bàn tỉnh QN.')}
      <dl class="facts-dl">
        <div>{E('dt', 'Full name', 'Tên đầy đủ')}<dd lang="vi">Quỹ “Vì những trái tim bé bỏng”</dd></div>
        <div>{E('dt', 'Type', 'Loại hình')}{E('dd', 'Non-profit charitable fund', 'Quỹ từ thiện phi lợi nhuận')}</div>
        <div>{E('dt', 'Establishment licence', 'Giấy phép thành lập')}{E('dd', 'Decision No. 315/UBND', 'Quyết định số 315/UBND')}</div>
        <div>{E('dt', 'Head office', 'Trụ sở')}{E('dd', 'Song Tra, Tran Phu Ward, QN City', 'Sông Trà, phường Trần Phú, TP QN')}</div>
      </dl>
    </div>""") + split(
    "Mission", "Sứ mệnh",
    "One purpose guides every decision the Fund makes.", "Một mục đích dẫn dắt mọi quyết định của Quỹ.",
    f"""<p class="quote">{T('Help children born with heart defects in QN reach the surgery they need, in time.', 'Giúp trẻ em mắc tim bẩm sinh ở QN được phẫu thuật kịp thời.')}</p>
    <div class="prose" style="margin-top:30px">
      {E('h3', 'What we hold to', 'Những điều Quỹ giữ vững')}
      <ul class="checks">
        {E('li', '<strong>Children first.</strong> Every decision starts from the child and their health.', '<strong>Trẻ em là trên hết.</strong> Mọi quyết định bắt đầu từ em nhỏ và sức khỏe của em.')}
        {E('li', '<strong>Right child, right purpose.</strong> Resources go where they were meant to go.', '<strong>Đúng người, đúng mục đích.</strong> Nguồn lực đến đúng nơi cần đến.')}
        {E('li', '<strong>Openness.</strong> The Fund reports on its organisation, activities and finances as the law requires.', '<strong>Công khai.</strong> Quỹ báo cáo về tổ chức, hoạt động và tài chính theo quy định pháp luật.')}
        {E('li', '<strong>Working together.</strong> Hospitals, partners and families each play a part.', '<strong>Cùng chung tay.</strong> Bệnh viện, đối tác và gia đình đều góp phần.')}
      </ul>
    </div>""", cls="alt")

# ---------------- Programme ----------------
programme = page_hero("Programme", "Chương trình", "Heart surgery support programme", "Chương trình hỗ trợ phẫu thuật tim",
                      "Congenital heart surgery for disadvantaged children across QN province.",
                      "Phẫu thuật tim bẩm sinh cho trẻ em có hoàn cảnh khó khăn trên địa bàn tỉnh QN.") + split(
    "Why this programme exists", "Vì sao có chương trình này",
    "A heart operation can be beyond the means of a family already struggling.",
    "Một ca mổ tim có thể vượt quá khả năng của gia đình vốn đã khó khăn.",
    f"""<div class="prose">
      {E('p', 'Many children in the disadvantaged areas of QN are born with congenital heart defects, yet their families cannot afford timely surgery. For some defects, waiting makes treatment harder.',
         'Nhiều em nhỏ ở vùng khó khăn của QN sinh ra đã mắc dị tật tim bẩm sinh, nhưng gia đình không đủ điều kiện để mổ kịp thời. Với một số dị tật, càng chờ lâu càng khó điều trị.')}
      {E('p', 'The Fund stands beside these families. It works with hospitals and humanitarian partners to help cover the cost of heart operations.',
         'Quỹ đồng hành cùng những gia đình này, phối hợp với bệnh viện và các đối tác nhân đạo để hỗ trợ chi phí phẫu thuật tim cho các em.')}
      {E('h3', 'Who the programme is for', 'Chương trình dành cho ai')}
      <ul class="checks">
        {E('li', 'Children living in QN province', 'Trẻ em đang sinh sống tại tỉnh QN')}
        {E('li', 'Diagnosed with, or suspected of having, a congenital heart defect', 'Đã được chẩn đoán hoặc nghi ngờ mắc dị tật tim bẩm sinh')}
        {E('li', 'From families in difficult circumstances', 'Thuộc gia đình có hoàn cảnh khó khăn')}
      </ul>
    </div>""") + split(
    "How support works", "Quỹ hỗ trợ như thế nào",
    "Four steps from the first conversation to the operation.", "Bốn bước từ cuộc trao đổi đầu tiên đến ca phẫu thuật.",
    rows(STEPS, numbered=True) + f"""<div class="note">{E('p', 'When you contact the Fund, it helps to have the child’s medical records or diagnosis, a contact number for the family, and a short description of the family’s situation.',
        'Khi liên hệ với Quỹ, gia đình nên chuẩn bị hồ sơ bệnh án hoặc kết quả chẩn đoán của em, số điện thoại liên lạc và vài dòng về hoàn cảnh gia đình.')}</div>""", cls="alt") + split(
    "How resources are used", "Nguồn lực được sử dụng ra sao",
    "The Fund follows its charter and Vietnamese regulations on the financial management of social and charitable funds.",
    "Quỹ thực hiện theo Điều lệ và quy định pháp luật về quản lý tài chính đối với quỹ xã hội, quỹ từ thiện.",
    f"""<ul class="checks">
      {E('li', 'Contributions designated for a specific purpose or recipient are received and used for exactly that.', 'Các khoản tài trợ có mục đích, địa chỉ cụ thể được tiếp nhận và sử dụng đúng như vậy.')}
      {E('li', 'Support is delivered as authorised by the individuals and organisations that provide it.', 'Việc hỗ trợ được thực hiện theo đúng ủy quyền của cá nhân, tổ chức tài trợ.')}
      {E('li', 'Income and expenditure are reported publicly as required by law.', 'Thu, chi được báo cáo công khai theo quy định pháp luật.')}
    </ul>
    <a class="arrow-link" href="minh-bach.html">{T('Transparency and accountability', 'Minh bạch và trách nhiệm giải trình')}</a>""")

# ---------------- Activities ----------------
ACT_LONG = [
    ("screen", "Congenital heart screening", "Khám sàng lọc tim bẩm sinh",
     "Many heart defects show few signs in the first years of life. The Fund works with health facilities to organise check-ups and screenings in disadvantaged areas of QN province, so that defects are found while treatment is most effective.",
     "Nhiều dị tật tim ít biểu hiện trong những năm đầu đời. Quỹ phối hợp với các cơ sở y tế tổ chức khám, sàng lọc tại vùng khó khăn của tỉnh QN để phát hiện bệnh khi việc điều trị còn hiệu quả nhất."),
    ("family", "Standing beside families", "Đồng hành cùng gia đình bệnh nhi",
     "A diagnosis leaves parents with many questions: which hospital, which programme, what paperwork. The Fund helps families find their way to the right hospitals and surgery programmes.",
     "Sau khi nhận chẩn đoán, cha mẹ có rất nhiều băn khoăn: bệnh viện nào, chương trình nào, thủ tục ra sao. Quỹ hướng dẫn gia đình tìm đến đúng bệnh viện và chương trình phẫu thuật."),
    ("link", "Medical and humanitarian partnerships", "Kết nối y tế và nhân đạo",
     "No single organisation can do this alone. The Fund acts as a bridge between hospitals, humanitarian organisations in Vietnam and abroad, and the children who need their help.",
     "Không tổ chức nào làm được việc này một mình. Quỹ là cầu nối giữa bệnh viện, các tổ chức nhân đạo trong và ngoài nước với những em nhỏ đang cần giúp đỡ."),
    ("voice", "Raising awareness", "Truyền thông cộng đồng",
     "The Fund shares knowledge about congenital heart disease and the stories of children on their journey through surgery, so that parents, teachers and communities recognise the signs sooner.",
     "Quỹ chia sẻ kiến thức về bệnh tim bẩm sinh và câu chuyện của các em trên hành trình phẫu thuật, để cha mẹ, thầy cô và cộng đồng nhận biết dấu hiệu bệnh sớm hơn."),
]
activities = page_hero("Activities", "Hoạt động", "Our activities", "Các hoạt động của Quỹ",
                       "How the Fund supports children living with congenital heart disease.",
                       "Quỹ hỗ trợ trẻ em mắc bệnh tim bẩm sinh bằng những việc làm cụ thể.") + split(
    "Four lines of work", "Bốn mảng hoạt động",
    "Each one removes an obstacle between a child and the surgery they need.",
    "Mỗi hoạt động gỡ bỏ một rào cản giữa em nhỏ và ca phẫu thuật em cần.",
    rows(ACT_LONG)) + split(
    "Who we work with", "Quỹ làm việc cùng ai",
    "The Fund’s work depends on cooperation.", "Công việc của Quỹ dựa trên sự phối hợp.",
    f"""<ul class="checks">
      {E('li', '<strong>Families</strong> of children with congenital heart disease', '<strong>Gia đình</strong> của trẻ mắc bệnh tim bẩm sinh')}
      {E('li', '<strong>Health facilities and hospitals</strong> that screen, diagnose and operate', '<strong>Cơ sở y tế, bệnh viện</strong> thực hiện khám sàng lọc, chẩn đoán và phẫu thuật')}
      {E('li', '<strong>Humanitarian organisations</strong> in Vietnam and abroad', '<strong>Tổ chức nhân đạo</strong> trong và ngoài nước')}
      {E('li', '<strong>Agencies, organisations and individuals</strong> who care about children’s health', '<strong>Cơ quan, tổ chức, cá nhân</strong> quan tâm đến sức khỏe trẻ em')}
    </ul>""", cls="alt")

# ---------------- Heart health ----------------
knowledge = page_hero("Heart health", "Kiến thức tim mạch", "Understanding congenital heart disease", "Hiểu về bệnh tim bẩm sinh",
                      "A short guide for parents and carers: what it is, the signs to watch for, and when to see a doctor.",
                      "Hướng dẫn ngắn cho cha mẹ và người chăm sóc: bệnh là gì, dấu hiệu cần chú ý và khi nào nên đưa trẻ đi khám.") + split(
    "What it is", "Bệnh tim bẩm sinh là gì",
    "The most common type of birth defect.", "Loại dị tật bẩm sinh thường gặp nhất.",
    f"""<div class="prose">
      {E('p', 'Congenital heart disease means the heart or the large blood vessels near it did not form normally before birth. It may be a hole between heart chambers, a narrowed valve or vessel, or a more complex combination.',
         'Bệnh tim bẩm sinh là khi tim hoặc các mạch máu lớn gần tim hình thành không bình thường từ trong bào thai. Đó có thể là lỗ thông giữa các buồng tim, van tim hoặc mạch máu bị hẹp, hoặc dị tật phức tạp hơn.')}
      {E('p', 'About 1 in 100 babies worldwide is born with a heart defect. Some are mild and only need monitoring. Others need a procedure or surgery, sometimes in the first months of life.',
         'Trên thế giới, khoảng 1 trong 100 trẻ sinh ra mắc dị tật tim. Một số trường hợp nhẹ, chỉ cần theo dõi. Một số khác cần can thiệp hoặc phẫu thuật, có khi ngay trong những tháng đầu đời.')}
      {E('p', 'With timely treatment, many children grow up, go to school and play like their friends.',
         'Được điều trị kịp thời, nhiều em lớn lên, đến trường và vui chơi như bạn bè cùng trang lứa.')}
    </div>""") + split(
    "Signs to watch for", "Dấu hiệu cần chú ý",
    "One sign alone does not mean a heart defect, but it is a reason to have the child examined.",
    "Một dấu hiệu riêng lẻ chưa chắc là bệnh tim, nhưng là lý do để đưa trẻ đi khám.",
    f"""<div class="prose">
      {E('h3', 'In babies', 'Ở trẻ sơ sinh và trẻ nhỏ')}
      <ul class="checks">
        {E('li', 'Fast or laboured breathing, chest pulling in with each breath', 'Thở nhanh, thở gắng sức, rút lõm lồng ngực')}
        {E('li', 'Bluish lips, tongue or fingertips, especially when crying or feeding', 'Môi, lưỡi, đầu ngón tay tím, nhất là khi khóc hoặc bú')}
        {E('li', 'Poor feeding, stopping often to rest, sweating while feeding', 'Bú kém, bú ngắt quãng, vã mồ hôi khi bú')}
        {E('li', 'Slow weight gain', 'Chậm tăng cân')}
      </ul>
      {E('h3', 'In older children', 'Ở trẻ lớn hơn')}
      <ul class="checks">
        {E('li', 'Tiring much faster than other children during play', 'Nhanh mệt hơn hẳn các bạn khi vui chơi, vận động')}
        {E('li', 'Shortness of breath, fainting or chest pain with exertion', 'Khó thở, ngất hoặc đau ngực khi gắng sức')}
        {E('li', 'Frequent chest infections', 'Hay viêm phổi, viêm phế quản tái đi tái lại')}
      </ul>
    </div>""", cls="alt") + split(
    "What parents can do", "Cha mẹ nên làm gì",
    "Early examination makes the biggest difference.", "Đi khám sớm tạo ra khác biệt lớn nhất.",
    f"""<ol class="rows">
      <li><span class="num">01</span><div>{E('h3', 'See a doctor', 'Đưa trẻ đi khám')}{E('p', 'Take the child to a health facility. A doctor can listen to the heart and refer the child for an echocardiogram if needed.', 'Đưa trẻ đến cơ sở y tế. Bác sĩ sẽ nghe tim và chỉ định siêu âm tim nếu cần.')}</div></li>
      <li><span class="num">02</span><div>{E('h3', 'Keep every record', 'Giữ lại mọi giấy tờ')}{E('p', 'Keep ultrasound results, diagnoses and prescriptions together. They are needed at every later step.', 'Giữ kết quả siêu âm, chẩn đoán, đơn thuốc ở một chỗ. Các bước sau đều cần đến.')}</div></li>
      <li><span class="num">03</span><div>{E('h3', 'Ask for help early', 'Tìm sự hỗ trợ sớm')}{E('p', 'If the cost of treatment is beyond the family’s means, contact the Fund. Do not wait until the child’s condition worsens.', 'Nếu chi phí điều trị vượt quá khả năng của gia đình, hãy liên hệ với Quỹ. Đừng chờ đến khi bệnh của trẻ nặng hơn.')}</div></li>
    </ol>
    <div class="note">{E('p', 'This page gives general information and does not replace a doctor’s examination. If a child has severe difficulty breathing or turns blue, go to the nearest emergency department.',
        'Nội dung trang này mang tính thông tin chung, không thay thế việc khám bệnh của bác sĩ. Nếu trẻ khó thở nặng hoặc tím tái, hãy đưa trẻ đến cơ sở cấp cứu gần nhất.')}</div>""")

# ---------------- Transparency ----------------
FAQ = [
    ("Is the Fund a legally registered organisation?", "Quỹ có được cấp phép hoạt động không?",
     "Yes. The Fund’s establishment licence and charter were approved under Decision No. 315/UBND. It has its own legal status, official seal and bank account.",
     "Có. Quỹ được cấp Giấy phép thành lập và công nhận Điều lệ theo Quyết định số 315/UBND, có tư cách pháp nhân, con dấu và tài khoản riêng."),
    ("Does this website collect donations?", "Website này có nhận đóng góp không?",
     "No. This website introduces the Fund and shares information about congenital heart disease. It does not collect donations online.",
     "Không. Website giới thiệu về Quỹ và chia sẻ kiến thức về bệnh tim bẩm sinh, không nhận đóng góp trực tuyến."),
    ("Who supervises the Fund?", "Ai giám sát hoạt động của Quỹ?",
     "The Fund is inspected by the competent state authorities and overseen by its own Supervisory Board.",
     "Quỹ chịu sự thanh tra, kiểm tra của cơ quan nhà nước có thẩm quyền và sự giám sát của Ban Kiểm soát Quỹ."),
    ("How can a family ask for support?", "Gia đình cần hỗ trợ thì liên hệ thế nào?",
     f'{"Call " + PHONE_SHOW + ", write" if PHONE_SHOW else "Write"} to {EMAIL}, or use the form on the <a href="lien-he.html">Contact page</a>.',
     f'{"Gọi " + PHONE_SHOW + ", gửi" if PHONE_SHOW else "Gửi"} thư đến {EMAIL} hoặc dùng mẫu trên <a href="lien-he.html">trang Liên hệ</a>.'),
]
faq_html = '<div class="faq">' + "".join(
    f"<details><summary>{T(q_en, q_vi)}</summary>{E('p', a_en, a_vi)}</details>" for q_en, q_vi, a_en, a_vi in FAQ) + "</div>"
transparency = page_hero("Transparency", "Minh bạch", "Transparency and accountability", "Minh bạch và trách nhiệm giải trình",
                         "The Fund’s work is supervised in accordance with Vietnamese law.",
                         "Hoạt động của Quỹ được giám sát theo quy định pháp luật Việt Nam.") + split(
    "Four commitments", "Bốn cam kết",
    "What anyone can expect of the Fund.", "Những điều ai cũng có thể trông đợi ở Quỹ.",
    rows(PRINCIPLES)) + split(
    "Common questions", "Câu hỏi thường gặp",
    "Short answers about the Fund’s status and how it works.", "Trả lời ngắn gọn về tư cách và cách hoạt động của Quỹ.",
    faq_html, cls="alt")

# ---------------- Contact ----------------
contact = page_hero("Contact", "Liên hệ", "Contact the Fund", "Liên hệ với Quỹ",
                    "For families, health workers, partners and anyone who wants to know more about the Fund.",
                    "Dành cho gia đình bệnh nhi, cán bộ y tế, đối tác và bất kỳ ai muốn tìm hiểu thêm về Quỹ.") + f"""
  <section class="section">
    <div class="wrap split">
      <div class="lead-col">
        {E('h2', 'Reach us', 'Thông tin liên hệ')}
        <div class="rule"></div>
        <ul class="contact-list">
          <li>{ICON['pin']}<div><small>{T('Head office', 'Trụ sở')}</small><span class="v">{T('Song Tra, Tran Phu Ward, QN City', 'Sông Trà, phường Trần Phú, TP QN')}</span></div></li>
          {f'<li>{ICON["phone"]}<div><small>{T("Phone", "Điện thoại")}</small><a href="tel:{PHONE_TEL}">{PHONE_SHOW}</a></div></li>' if PHONE_SHOW else ''}
          <li>{ICON['mail']}<div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        </ul>
      </div>
      <div>
        <form class="form" action="https://formsubmit.co/{EMAIL}" method="POST">
          {E('h3', 'Send us a message', 'Gửi lời nhắn cho Quỹ')}
          <input type="hidden" name="_subject" value="New message from the For Little Hearts Fund website">
          <input type="hidden" name="_captcha" value="false">
          <input type="hidden" name="_template" value="table">
          <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
          <label for="cf-name">{T('Full name', 'Họ và tên')}<input type="text" id="cf-name" name="Full name" autocomplete="name" required></label>
          <label for="cf-email">{T('Your email', 'Email của bạn')}<input type="email" id="cf-email" name="Email" autocomplete="email" required></label>
          <label for="cf-phone">{T('Phone (optional)', 'Số điện thoại (không bắt buộc)')}<input type="tel" id="cf-phone" name="Phone" autocomplete="tel"></label>
          <label for="cf-message">{T('Message', 'Nội dung')}<textarea id="cf-message" name="Message" rows="5" required></textarea></label>
          <button type="submit" class="btn btn-wine">{T('Send message', 'Gửi lời nhắn')}</button>
        </form>
      </div>
    </div>
  </section>"""

notfound = f"""
  <section class="page-hero">
    <div class="wrap">
      <p class="crumbs">404</p>
      {E('h1', 'This page could not be found', 'Không tìm thấy trang này')}
      {E('p', 'The link may be old or mistyped.', 'Đường dẫn có thể đã cũ hoặc gõ chưa đúng.')}
      <p style="margin-top:28px"><a class="btn btn-gold" href="/">{T('Back to the home page', 'Về trang chủ')}</a></p>
    </div>
  </section>"""

NAME_EN, NAME_VI = "For Little Hearts Fund", "Quỹ Vì những trái tim bé bỏng"
PAGES = [
    ("index.html", f"{NAME_EN} | QN, Vietnam", f"{NAME_VI} | QN",
     "For Little Hearts Fund is a non-profit charity established under Decision 315/UBND, supporting congenital heart surgery for disadvantaged children in QN province, Vietnam.", home, False),
    ("gioi-thieu.html", f"About | {NAME_EN}", f"Giới thiệu | {NAME_VI}",
     "About For Little Hearts Fund, a non-profit charitable organisation in QN, Vietnam, established under Decision 315/UBND.", about, True),
    ("chuong-trinh.html", f"Heart surgery programme | {NAME_EN}", f"Chương trình | {NAME_VI}",
     "How For Little Hearts Fund supports congenital heart surgery for disadvantaged children in QN province, Vietnam.", programme, True),
    ("hoat-dong.html", f"Activities | {NAME_EN}", f"Hoạt động | {NAME_VI}",
     "Activities of For Little Hearts Fund: heart screening, support for families, medical partnerships and community awareness.", activities, True),
    ("kien-thuc.html", f"Understanding congenital heart disease | {NAME_EN}", f"Hiểu về bệnh tim bẩm sinh | {NAME_VI}",
     "A short guide for parents: what congenital heart disease is, the signs to watch for in babies and children, and when to see a doctor.", knowledge, True),
    ("minh-bach.html", f"Transparency | {NAME_EN}", f"Minh bạch | {NAME_VI}",
     "Transparency and accountability of For Little Hearts Fund under Vietnamese law.", transparency, True),
    ("lien-he.html", f"Contact | {NAME_EN}", f"Liên hệ | {NAME_VI}",
     "Contact For Little Hearts Fund in QN, Vietnam.", contact, False),
    ("404.html", f"Page not found | {NAME_EN}", f"Không tìm thấy trang | {NAME_VI}",
     "Page not found.", notfound, False),
]

for fname, t_en, t_vi, desc, main, cta in PAGES:
    html = layout(fname, t_en, t_vi, desc, main, cta)
    if fname == "404.html":  # served from any path, so use absolute links
        for h in ["index.html", "css/", "js/"] + [n[0] for n in NAV]:
            html = html.replace(f'="{h}', f'="/{h}')
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(html)

prio = {"index.html": "1.0", "minh-bach.html": "0.6", "lien-he.html": "0.6"}
urls = "".join(
    f"  <url>\n    <loc>{SITE}{'' if p[0] == 'index.html' else p[0]}</loc>\n    <priority>{prio.get(p[0], '0.8')}</priority>\n  </url>\n"
    for p in PAGES if p[0] != "404.html")
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
print("built", len(PAGES), "pages")
