import os

# --- 1. RENK HARİTASI ---
# 0: Şeffaf, 1: Ten, 2: Siyah(Saç/Detay), 3: Gri(Ceket), 4: Zombi Yeşili, 5: Kan, 6: İhanetçi Mavisi
COLOR_MAP_JS = """{
    0: 'transparent',
    1: '#ffdbac',
    2: '#1a1a1a',
    3: '#555555',
    4: '#4a5d4e',
    5: '#8b0000',
    6: '#2b4c7e'
}"""

# --- 2. DİNAMİK ANİMASYON MATRİSLERİ (15x15 Detaylı Pixel Tasarımları) ---
# Ana Karakter (Naho) - Durma, Sol Adım, Sağ Adım
NAHO_IDLE = [
    [0, 0, 0, 0, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 1, 1, 1, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 1, 1, 1, 1, 1, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 1, 2, 1, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 1, 1, 1, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0],
    [0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0],
    [0, 0, 3, 3, 3, 5, 3, 3, 5, 3, 3, 0, 0, 0, 0],
    [0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0],
    [0, 0, 0, 0, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]
NAHO_WALK1 = [  # Sol Adım Önde
    [0, 0, 0, 0, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 1, 1, 1, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 1, 1, 1, 1, 1, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 1, 2, 1, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 1, 1, 1, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0],
    [0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0],
    [0, 0, 3, 3, 3, 5, 3, 3, 5, 3, 3, 0, 0, 0, 0],
    [0, 0, 0, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 2, 0, 0, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 2, 2, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]
NAHO_WALK2 = [  # Sağ Adım Önde
    [0, 0, 0, 0, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 1, 1, 1, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 1, 1, 1, 1, 1, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 1, 2, 1, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 1, 1, 1, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0],
    [0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0],
    [0, 0, 3, 3, 3, 5, 3, 3, 5, 3, 3, 0, 0, 0, 0],
    [0, 0, 0, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0],
    [0, 0, 2, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

# İhanetçi NPC (Garrick)
GARRICK_MATRIS = [
    [0, 0, 0, 0, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 1, 1, 1, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 1, 1, 1, 1, 1, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 2, 1, 2, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 1, 1, 1, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 6, 6, 6, 6, 6, 6, 6, 0, 0, 0, 0, 0],
    [0, 0, 6, 6, 6, 6, 6, 6, 6, 6, 6, 0, 0, 0, 0],
    [0, 0, 6, 6, 6, 6, 2, 6, 6, 6, 6, 0, 0, 0, 0],
    [0, 0, 6, 6, 6, 6, 6, 6, 6, 6, 6, 0, 0, 0, 0],
    [0, 0, 0, 0, 6, 6, 6, 6, 6, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

# Zombi Matrisi
ZOMBI_MATRIS = [
    [0, 0, 0, 0, 4, 4, 4, 4, 4, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 4, 4, 4, 5, 4, 4, 4, 0, 0, 0, 0, 0],
    [0, 0, 4, 4, 4, 2, 4, 4, 4, 2, 4, 4, 0, 0, 0],
    [0, 0, 4, 4, 4, 4, 4, 5, 4, 4, 4, 4, 0, 0, 0],
    [0, 0, 0, 0, 4, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0],
    [0, 0, 0, 0, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0, 0],
    [0, 0, 0, 4, 4, 4, 4, 5, 4, 4, 4, 0, 0, 0, 0],
    [0, 0, 4, 0, 4, 4, 4, 4, 4, 4, 0, 4, 0, 0, 0],
    [0, 0, 4, 0, 4, 4, 4, 0, 4, 4, 0, 4, 0, 0, 0],
    [0, 0, 0, 0, 4, 4, 4, 0, 4, 4, 4, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0],
    [0, 0, 0, 2, 2, 2, 0, 0, 0, 2, 2, 2, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

# --- 3. KESİNTİSİZ VE DERİN HİKAYE AĞACI (TWD) ---
HIKAYE_AGACI = {
    # --- BÖLÜM 1: HASTANEDEN KAÇIŞ ---
    "baslangic": {
        "text": "Gözlerini açtığında terk edilmiş bir hastane odasındasın. Koridordan garip hırıltılar geliyor. Kapının arkasında tekinsiz bir gölge var...",
        "type": "story",
        "secenekler": [
            {"text": "Yataktan sessizce kalk ve camdan dışarı bak.", "target": "camdan_bak"},
            {"text": "Yavaşça kapıya doğru ilerle ve arala.", "target": "kapiyi_ac"}
        ]
    },
    "camdan_bak": {
        "text": "Dışarısı tam bir cehennem. Sokaklar ters dönmüş arabalar ve yürüyen cesetlerle dolu. Odada kalmak artık güvenli değil, tek çıkış kapı.",
        "type": "story",
        "secenekler": [
            {"text": "Kapıya yönel ve koridora çık.", "target": "kapiyi_ac"}
        ]
    },
    "kapiyi_ac": {
        "text": "Kapıyı açtığın an çürümüş derisiyle aç bir zombi üzerine atılıyor! Reflekslerin seni kurtarabilir.",
        "type": "story",
        "secenekler": [
            {"text": "Yatağın yanındaki serum askısını kap ve zombiye vur!", "target": "zombi_vur"},
            {"text": "Geriye doğru kaç ve kapıyı zombinin yüzüne kapat!", "target": "kapi_kapat"}
        ]
    },
    "zombi_vur": {
        "text": "Sert bir darbeyle zombiyi yere serdin ama serum askısı kırıldı. Koridorun sonundan başka ayak sesleri geliyor, bahçeye kaçmalısın!",
        "type": "story",
        "secenekler": [
            {"text": "Hızla merdivenlere doğru koş.", "target": "merdiven_kac"}
        ]
    },
    "kapi_kapat": {
        "text": "Kapıyı kapattın ama zombi kapıyı kırarcasına yumrukluyor. Ahşap kapı fazla dayanmayacak, odada sıkıştın ve pencereler demirli! (Kötü Son)",
        "type": "story",
        "secenekler": [
            {"text": "Yeniden Başla", "target": "baslangic"}
        ]
    },
    "merdiven_kac": {
        "text": "Merdivenlerden aşağı nefes nefese indin ve hastane bahçesine çıktın. Karşında askeri bir jip duruyor, anahtarı üzerinde! Ama arkanda koca bir zombi sürüsü belirdi!",
        "type": "story",
        "secenekler": [
            {"text": "Jipe atla, gaza bas ve ormana doğru sür!", "target": "ormana_yolculuk"}
        ]
    },

    # --- BÖLÜM 2: YENİ İNSANLAR VE İHANETÇİ KAMP ---
    "ormana_yolculuk": {
        "text": "Jiple günlerce sürdün fakat sonunda benzin bitti. Orman yolunda çaresizce ilerlerken karşına silahlı bir grup çıktı. Liderleri Garrick dostça gülümsüyor: 'Sakin ol evlat, bizden zarar gelmez. Güvenli kampımıza katılmak ister misin?'",
        "type": "story",
        "secenekler": [
            {"text": "Güvenli görünüyorlar, kampa katılmayı kabul et.", "target": "kampa_git"},
            {"text": "Silahını doğrult ve arkaya doğru yavaşça geri çekil.", "target": "gerile_secenek"}
        ]
    },
    "kampa_git": {
        "text": "Kampa vardınız, sıcak yemek verdiler. Ancak gece yarısı Garrick'in çadırından fısıltılar duydun: 'Çocuğun çantasındaki tüm erzakları ve jip parçalarını alıp onu zombilerin yoğun olduğu vadiye bırakacağız.' İhanete uğradın!",
        "type": "story",
        "secenekler": [
            {"text": "Gizlice kamptan kaçmak için hemen harekete geç!", "target": "serbest_yurume_1"}
        ]
    },
    "gerile_secenek": {
        "text": "Garrick sırıttı: 'Burada kuralları biz koyarız!' Adamları seni çevreledi ve kafana silah dipçiğiyle vurarak bayılttı. Uyandığında kampta kilitliydin ve tüm eşyaların çalınmıştı.",
        "type": "story",
        "secenekler": [
            {"text": "Hücrenin kapısını zorla ve gece karanlığında kaçmayı dene!", "target": "serbest_yurume_1"}
        ]
    },

    # --- BÖLÜM 3: OYNANABİLİR OYUN ALANI (MİNİ GAMEPLAY) ---
    "serbest_yurume_1": {
        "text": "DOKUNMATİK TUŞLARI KULLAN: Garrick ve adamlarına yakalanmadan sağ taraftaki mavi güvenli çıkış çizgisine ulaşmalısın!",
        "type": "gameplay",
        "secenekler": []
    },
    "yakalandin": {
        "text": "Garrick'in nöbetçileri seni fark etti! Seni yakalayıp kampa geri götürdüler ve ölüme terk ettiler... (Kötü Son)",
        "type": "story",
        "secenekler": [
            {"text": "Geri Dön ve Kaçışı Tekrar Dene", "target": "serbest_yurume_1"}
        ]
    },

    # --- BÖLÜM 4: SİSLİ KASABA VE YENİ TEHLİKELER ---
    "kacis_basarili": {
        "text": "Harika! Kamptan sağ çıkmayı başardın. Önünde yoğun sis altında terk edilmiş bir kasaba var. Girişteki tabelada yarısı silinmiş bir yazı var: 'U-Z-A-K D-U-R-U-N'. Sokaklardan tekerlek sesleri geliyor.",
        "type": "story",
        "secenekler": [
            {"text": "Sisin içine dal, markete girip saklan.", "target": "markete_gir"},
            {"text": "Tekerlek sesine doğru gizlice yaklaş, ne olduğunu gör.", "target": "tekerlek_sesi"}
        ]
    },
    "markete_gir": {
        "text": "Markete girdin, raflar bomboş. Arkadaki depodan hırıltılar yükseliyor. Tam çıkacakken kapıda Garrick'in iz sürücü adamlarından birini gördün! Seni arıyor.",
        "type": "story",
        "secenekler": [
            {"text": "Arka depoya zombilerin yanına saklan.", "target": "depoya_saklan"},
            {"text": "Yerdeki boş şişeyi alıp uzağa fırlatarak dikkatini dağıt.", "target": "sise_firlat"}
        ]
    },
    "depoya_saklan": {
        "text": "Depoya girdin ama karanlıkta zombiler doğrudan üzerine çullandı! Çığlık atamadın bile... (Kötü Son)",
        "type": "story",
        "secenekler": [
            {"text": "Kasaba Girişine Geri Dön", "target": "kacis_basarili"}
        ]
    },
    "sise_firlat": {
        "text": "Şişe büyük bir gürültüyle kırıldı. İz sürücü sesin geldiği yöne koşarken sen arkasından sessizce sıyrıldın ve kasaba meydanına ulaştın. Orada yalnız bir kız zombilerle savaşıyor!",
        "type": "story",
        "secenekler": [
            {"text": "Silahını çek ve kıza yardım et.", "target": "kiza_yardim"},
            {"text": "Bulaşma, onun yem olmasını fırsat bilip uzaklaş.", "target": "yalniz_devam"}
        ]
    },
    "tekerlek_sesi": {
        "text": "Sesin kaynağı zombilerle dolu bir market arabasını iten çılgın bir yağmacıymış! Seni fark ettiği an çığlık atarak zombileri üzerine çekti. Kaçacak yerin kalmadı... (Kötü Son)",
        "type": "story",
        "secenekler": [
            {"text": "Kasaba Girişine Geri Dön", "target": "kacis_basarili"}
        ]
    },
    "kiza_yardim": {
        "text": "Zombileri temizlediniz. Kız derin bir nefes aldı: 'Adım Clementine. Garrick'in kampından kaçtın değil mi? Ben de onların eski kurbanıyım. Birlikte çok daha güçlüyüz.' Gerçek bir dost kazandın! Hikayenin 1. Sezonu Burada Bitti!",
        "type": "story",
        "secenekler": [
            {"text": "Oyunu En Baştan Oyna", "target": "baslangic"}
        ]
    },
    "yalniz_devam": {
        "text": "Kızı geride bıraktın ama tek başına ilerlerken sisin içinde yönünü kaybettin. Arkandan yaklaşan devasa bir zombi sürüsü etrafını sardı... Keşke bir ortağın olsaydı. (Kötü Son)",
        "type": "story",
        "secenekler": [
            {"text": "Kasaba Girişine Geri Dön", "target": "kacis_basarili"}
        ]
    }
}


def web_kodlarini_uret():
    html_icerik = f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Zombi Kıyameti: Tam Sezon</title>
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; user-select: none; }}
        body {{ 
            background-color: #0b0c10; color: #c5c6c7; font-family: 'Courier New', Courier, monospace;
            display: flex; flex-direction: column; align-items: center; justify-content: flex-start;
            min-height: 100vh; overflow: hidden; padding: 5px;
        }}
        #game-container {{
            width: 100%; max-width: 430px; height: 98vh;
            border: 2px solid #1f2833; background-color: #1f2833;
            border-radius: 10px; display: flex; flex-direction: column;
            box-shadow: 0 0 25px rgba(139, 0, 0, 0.6); position: relative;
        }}
        #canvas-area {{
            flex: 1.2; background-color: #050505; position: relative;
            border-bottom: 2px solid #1f2833; border-top-left-radius: 8px; border-top-right-radius: 8px;
        }}
        canvas {{ width: 100%; height: 100%; display: block; }}
        #story-area {{
            flex: 1; padding: 12px; display: flex; flex-direction: column;
            justify-content: space-between; background-color: #0f0f12;
            border-bottom-left-radius: 8px; border-bottom-right-radius: 8px;
        }}
        #text-box {{ font-size: 14px; line-height: 1.4; color: #66fcf1; min-height: 70px; }}
        #options-box {{ display: flex; flex-direction: column; gap: 8px; }}
        .btn {{
            background-color: #1f2833; color: #fff; border: 1px solid #66fcf1;
            padding: 12px; font-size: 13px; font-family: inherit; border-radius: 5px;
            cursor: pointer; text-align: left; transition: 0.1s;
        }}
        .btn:active {{ background-color: #45a29e; color: #000; }}

        #dpad {{
            display: none; grid-template-columns: repeat(3, 50px); grid-template-rows: repeat(3, 50px);
            gap: 5px; justify-content: center; margin: 10px auto 0 auto;
        }}
        .dbtn {{
            background-color: #222; border: 2px solid #66fcf1; color: white;
            font-weight: bold; border-radius: 8px; display: flex; align-items: center;
            justify-content: center; font-size: 18px;
        }}
        .dbtn:active {{ background-color: #66fcf1; color: black; }}
    </style>
</head>
<body>

<div id="game-container">
    <div id="canvas-area">
        <canvas id="gameCanvas"></canvas>
    </div>
    <div id="story-area">
        <div id="text-box">Yükleniyor...</div>
        <div id="options-box"></div>

        <div id="dpad">
            <div></div><div class="dbtn" id="btn-up">▲</div><div></div>
            <div class="dbtn" id="btn-left">◀</div><div></div><div class="dbtn" id="btn-right">▶</div>
            <div></div><div class="dbtn" id="btn-down">▼</div><div></div>
        </div>
    </div>
</div>

<script>
    const storyData = {HIKAYE_AGACI};
    const colorMap = {COLOR_MAP_JS};

    const nahoFrames = [{NAHO_IDLE}, {NAHO_WALK1}, {NAHO_IDLE}, {NAHO_WALK2}];
    const garrickMatrix = {GARRICK_MATRIS};
    const zombiMatrix = {ZOMBI_MATRIS};

    const canvas = document.getElementById('gameCanvas');
    const ctx = canvas.getContext('2d');

    function resizeCanvas() {{
        canvas.width = canvas.parentElement.clientWidth;
        canvas.height = canvas.parentElement.clientHeight;
    }}
    window.addEventListener('resize', resizeCanvas);
    resizeCanvas();

    let playerX = 50, playerY = 100;
    let enemyX = 250, enemyY = 90;
    let playerFrame = 0;
    let animCounter = 0;
    let currentScene = "baslangic";
    let isMoving = false;

    function drawPixelArt(matrix, startX, startY, pixelSize) {{
        for (let r = 0; r < matrix.length; r++) {{
            for (let c = 0; c < matrix[r].length; c++) {{
                let colorIdx = matrix[r][c];
                if (colorIdx !== 0) {{
                    ctx.fillStyle = colorMap[colorIdx];
                    ctx.fillRect(startX + (c * pixelSize), startY + (r * pixelSize), pixelSize, pixelSize);
                }}
            }}
        }}
    }}

    function gameLoop() {{
        if (storyData[currentScene].type === "gameplay") {{
            ctx.fillStyle = "#030303";
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            let pSize = Math.floor(canvas.width / 40);

            ctx.fillStyle = "#66fcf1";
            ctx.fillRect(canvas.width - 15, 0, 15, canvas.height);

            enemyY += Math.sin(Date.now() / 300) * 2.0;
            drawPixelArt(garrickMatrix, enemyX, enemyY, pSize);

            if (isMoving) {{
                animCounter++;
                if (animCounter % 8 === 0) {{
                    playerFrame = (playerFrame + 1) % nahoFrames.length;
                }}
            }} else {{
                playerFrame = 0;
            }}

            drawPixelArt(nahoFrames[playerFrame], playerX, playerY, pSize);

            let dist = Math.hypot((playerX - enemyX), (playerY - enemyY));
            if (dist < 35) {{
                isMoving = false;
                renderScene("yakalandin");
            }}

            if (playerX > canvas.width - 35) {{
                isMoving = false;
                renderScene("kacis_basarili");
            }}
        }}
        requestAnimationFrame(gameLoop);
    }}

    function movePlayer(dx, dy) {{
        if (storyData[currentScene].type !== "gameplay") return;
        isMoving = true;
        playerX += dx * 7;
        playerY += dy * 7;

        if (playerX < 10) playerX = 10;
        if (playerY < 10) playerY = 10;
        if (playerY > canvas.height - 50) playerY = canvas.height - 50;
    }}

    function stopPlayer() {{
        isMoving = false;
    }}

    const setupDpad = (id, dx, dy) => {{
        const btn = document.getElementById(id);
        btn.addEventListener('touchstart', (e) => {{ e.preventDefault(); movePlayer(dx, dy); interval = setInterval(() => movePlayer(dx,dy), 50); }});
        btn.addEventListener('touchend', () => {{ clearInterval(interval); stopPlayer(); }});
        btn.addEventListener('mousedown', () => {{ movePlayer(dx, dy); interval = setInterval(() => movePlayer(dx,dy), 50); }});
        btn.addEventListener('mouseup', () => {{ clearInterval(interval); stopPlayer(); }});
    }};

    let interval;
    setupDpad('btn-up', 0, -1);
    setupDpad('btn-down', 0, 1);
    setupDpad('btn-left', -1, 0);
    setupDpad('btn-right', 1, 0);

    function renderScene(sceneKey) {{
        currentScene = sceneKey;
        const scene = storyData[sceneKey];
        const dpad = document.getElementById('dpad');
        const optionsBox = document.getElementById('options-box');

        document.getElementById('text-box').innerText = scene.text;
        optionsBox.innerHTML = "";

        if (scene.type === "gameplay") {{
            dpad.style.display = "grid";
            playerX = 30; playerY = canvas.height / 2;
        }} else {{
            dpad.style.display = "none";
            ctx.fillStyle = "#000000";
            ctx.fillRect(0, 0, canvas.width, canvas.height);
            let pSize = Math.floor(canvas.width / 32);

            // Sahneye Özel Görsel Çizim Mantığı
            if(sceneKey === "baslangic" || sceneKey === "camdan_bak") {{
                drawPixelArt(nahoFrames[0], canvas.width/2.6, canvas.height/3, pSize);
            }} else if(sceneKey === "kapiyi_ac") {{
                drawPixelArt(nahoFrames[0], canvas.width/6, canvas.height/3, pSize);
                drawPixelArt(zombiMatrix, canvas.width/1.8, canvas.height/3, pSize);
            }} else if(sceneKey === "ormana_yolculuk") {{
                drawPixelArt(nahoFrames[0], canvas.width/5, canvas.height/3, pSize);
                drawPixelArt(garrickMatrix, canvas.width/1.8, canvas.height/3, pSize);
            }} else if(sceneKey === "kiz_yardim") {{
                drawPixelArt(nahoFrames[0], canvas.width/4, canvas.height/3, pSize);
                ctx.fillStyle = "#66fcf1"; // Ortaklık sembolü yeşil/mavi piksel
                ctx.fillRect(canvas.width/2, canvas.height/2, 20, 20);
            }}

            scene.secenekler.forEach(opt => {{
                const button = document.createElement('button');
                button.className = "btn";
                button.innerText = opt.text;
                button.onclick = () => renderScene(opt.target);
                optionsBox.appendChild(button);
            }});
        }}
    }}

    setTimeout(() => {{
        renderScene("baslangic");
        gameLoop();
    }}, 150);
</script>
</body>
</html>
"""
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_icerik)
    print("🚀 Geri getirilen ve genişletilen tam sürüm index.html olarak derlendi!")


if __name__ == "__main__":
    web_kodlarini_uret()