import os


def build_game_site():
    html_content = """<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
    <title>Zombitale - Survival RPG</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            user-select: none;
            -webkit-user-select: none;
            touch-action: none;
        }
        body {
            background-color: #050505;
            font-family: 'Courier New', Courier, monospace;
            color: #ffffff;
            overflow: hidden;
            height: 100vh;
            height: 100dvh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        #game-container {
            width: 100%;
            max-width: 450px;
            height: 100%;
            max-height: 100dvh;
            background-color: #000000;
            display: flex;
            flex-direction: column;
            position: relative;
            border-left: 2px solid #111;
            border-right: 2px solid #111;
        }
        /* Ekranı yukarıda tutan oyun alanı */
        #viewport {
            flex: 1;
            position: relative;
            background-color: #000000;
            display: flex;
            justify-content: center;
            align-items: center;
            overflow: hidden;
        }
        canvas {
            display: block;
            image-rendering: pixelated;
            background-color: #000000;
        }
        /* UI Katmanları */
        #hud {
            position: absolute;
            top: 10px;
            left: 10px;
            right: 10px;
            display: flex;
            justify-content: space-between;
            font-size: 14px;
            color: #ff0033;
            text-shadow: 2px 2px #000;
            font-weight: bold;
            z-index: 10;
        }
        #inventory-display {
            background: rgba(0,0,0,0.7);
            padding: 4px 8px;
            border: 1px solid #333;
            color: #00ffcc;
            font-size: 12px;
        }
        /* Hikaye ve Seçenek Alanı */
        #story-panel {
            background-color: #0a0f1d;
            border-top: 4px solid #00ffcc;
            padding: 15px;
            min-height: 160px;
            max-height: 200px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            overflow-y: auto;
            z-index: 5;
        }
        #story-text {
            font-size: 14px;
            line-height: 1.5;
            color: #00ffcc;
            margin-bottom: 10px;
            word-wrap: break-word;
        }
        .choice-btn {
            background: #111625;
            color: #ffffff;
            border: 2px solid #334155;
            padding: 10px;
            margin-top: 6px;
            border-radius: 6px;
            cursor: pointer;
            font-family: inherit;
            font-size: 13px;
            text-align: left;
            width: 100%;
            transition: all 0.2s;
        }
        .choice-btn:active {
            background: #00ffcc;
            color: #000000;
            border-color: #ffffff;
        }
        /* Mobil Kontroller */
        #controls-panel {
            background-color: #070708;
            padding: 15px 10px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-top: 2px solid #1f2937;
            min-height: 130px;
        }
        .dpad {
            display: grid;
            grid-template-columns: repeat(3, 45px);
            grid-template-rows: repeat(3, 45px);
            gap: 5px;
        }
        .dpad-btn {
            background: #1e293b;
            border: 2px solid #475569;
            color: white;
            border-radius: 8px;
            display: flex;
            justify-content: center;
            align-items: center;
            font-size: 18px;
            font-weight: bold;
        }
        .dpad-btn:active {
            background: #00ffcc;
            color: black;
        }
        #btn-up { grid-column: 2; grid-row: 1; }
        #btn-left { grid-column: 1; grid-row: 2; }
        #btn-right { grid-column: 3; grid-row: 2; }
        #btn-down { grid-column: 2; grid-row: 3; }

        /* Aksiyon Butonları */
        .action-group {
            display: flex;
            flex-direction: column;
            gap: 10px;
        }
        .action-btn {
            width: 75px;
            height: 75px;
            border-radius: 50%;
            border: 3px solid #ff0055;
            background: #270014;
            color: #ff0055;
            font-size: 14px;
            font-weight: bold;
            font-family: inherit;
            display: flex;
            justify-content: center;
            align-items: center;
            box-shadow: 0 4px #000;
        }
        .action-btn:active {
            background: #ff0055;
            color: #000;
            transform: translateY(2px);
            box-shadow: 0 2px #000;
        }
        .back-btn {
            background: #1f2937;
            color: #9ca3af;
            border: 1px solid #4b5563;
            padding: 4px 8px;
            font-size: 11px;
            border-radius: 4px;
            cursor: pointer;
            align-self: flex-start;
        }
    </style>
</head>
<body>

<div id="game-container">
    <div id="viewport">
        <div id="hud">
            <span id="hp-display">HP: 100 / 100</span>
            <div id="inventory-display">Envanter: Boş</div>
        </div>
        <canvas id="gameCanvas"></canvas>
    </div>

    <div id="story-panel">
        <button class="back-btn" id="btn-back" style="display:none;">← Geri Dön</button>
        <div id="story-text">Yükleniyor...</div>
        <div id="choices-container"></div>
    </div>

    <div id="controls-panel">
        <div class="dpad">
            <div class="dpad-btn" id="btn-up">▲</div>
            <div class="dpad-btn" id="btn-left">◀</div>
            <div class="dpad-btn" id="btn-right">▶</div>
            <div class="dpad-btn" id="btn-down">▼</div>
        </div>
        <div class="action-group">
            <button class="action-btn" id="btn-shoot">ATEŞ</button>
        </div>
    </div>
</div>

<script>
    const canvas = document.getElementById('gameCanvas');
    const ctx = canvas.getContext('2d');

    // Mobil ekran en boy oranına göre canvas ölçekleme
    canvas.width = 400;
    canvas.height = 400;

    // Karakter Çizim Matrisleri (12x12 piksel)
    const characterSprites = {
        normal: [
            [0,0,0,1,1,1,1,1,0,0,0,0],
            [0,0,1,2,2,2,2,2,1,0,0,0],
            [0,0,1,2,3,2,3,2,1,0,0,0],
            [0,0,1,2,2,2,2,2,1,0,0,0],
            [0,0,0,1,2,2,2,1,0,0,0,0],
            [0,0,4,4,4,4,4,4,4,0,0,0],
            [0,4,4,4,5,4,5,4,4,4,0],
            [0,4,0,4,4,4,4,4,0,4,0],
            [0,0,0,4,4,4,4,4,0,0,0],
            [0,0,0,6,6,0,6,6,0,0,0],
            [0,0,0,6,6,0,6,6,0,0,0],
            [0,0,6,6,6,0,6,6,6,0,0]
        ],
        withGun: [
            [0,0,0,1,1,1,1,1,0,0,0,0],
            [0,0,1,2,2,2,2,2,1,0,0,0],
            [0,0,1,2,3,2,3,2,1,0,0,0],
            [0,0,1,2,2,2,2,2,1,0,0,0],
            [0,0,0,1,2,2,2,1,0,0,0,0],
            [0,0,4,4,4,4,4,4,4,0,0,0],
            [0,4,4,4,5,4,5,4,4,7,7],
            [0,4,0,4,4,4,4,4,7,7,0],
            [0,0,0,4,4,4,4,4,0,0,0],
            [0,0,0,6,6,0,6,6,0,0,0],
            [0,0,0,6,6,0,6,6,0,0,0],
            [0,0,6,6,6,0,6,6,6,0,0]
        ],
        zombie: [
            [0,0,0,8,8,8,8,8,0,0,0,0],
            [0,0,8,8,9,8,9,8,8,0,0,0],
            [0,0,8,8,8,8,8,8,8,0,0,0],
            [0,0,0,8,8,8,8,8,0,0,0,0],
            [0,8,8,8,8,8,8,8,8,8,0],
            [8,0,8,8,8,8,8,8,8,0,8],
            [8,0,8,8,8,8,8,8,8,0,8],
            [0,0,8,8,8,8,8,8,8,0,0],
            [0,0,0,8,8,8,8,8,0,0,0],
            [0,0,0,10,10,0,10,10,0,0],
            [0,0,0,10,10,0,10,10,0,0],
            [0,0,10,10,10,0,10,10,10,0]
        ]
    };

    const colorPalette = {
        0: null,       // Şeffaf
        1: '#1e293b',  // Saç/Kask
        2: '#fed7aa',  // Ten rengi
        3: '#000000',  // Gözler
        4: '#4b5563',  // Ceket/Gövde
        5: '#ef4444',  // Kırmızı Detaylar
        6: '#111827',  // Pantolon/Ayakkabı
        7: '#9ca3af',  // Silah (Metalik Gri)
        8: '#166534',  // Zombi Ten Rengi
        9: '#b91c1c',  // Zombi Gözleri
        10: '#064e3b'  // Zombi Kıyafeti
    };

    // Oyun Durumu Değişkenleri
    let player = { x: 180, y: 180, size: 32, hp: 100, hasGun: false, ammo: 0 };
    let zombies = [];
    let bullets = [];
    let currentRoom = "room1";
    let isFiring = false;
    let fireCooldown = 0;
    let currentHistory = [];

    // Dokunmatik ve Klavye Durum Kontrolü
    let keys = { up: false, down: false, left: false, right: false };

    // Hikaye Veri Ağacı
    const storyData = {
        room1: {
            text: "Gözlerini açtığında terk edilmiş bir hastane odasındasın. Koridordan garip hırıltılar geliyor. Kapının arkasında tekinsiz bir gölge var...",
            choices: [
                { text: "Yataktan sessizce kalk ve kapıdan koridora sız.", nextRoom: "corridor_start" },
                { text: "Odadaki çekmeceleri karıştır ve ipucu ara.", nextRoom: "search_drawer" }
            ]
        },
        search_drawer: {
            text: "Çekmeceleri hızla karıştırıyorsun. Paslı aletlerin arasında şarjörü dolu eski bir 9mm TABANCA buldun! Hemen beline takıyorsun.",
            action: () => { player.hasGun = true; player.ammo += 7; updateHUD(); },
            choices: [
                { text: "Silahını hazırla ve koridora çık.", nextRoom: "corridor_start" }
            ]
        },
        corridor_start: {
            text: "Koridor zifiri karanlık. Yerde kan izleri var. İleride iki adet mutasyona uğramış zombi ağır adımlarla sana doğru dönüyor! Savaş kaçınılmaz.",
            action: () => { spawnZombies(2); },
            choices: [
                { text: "Zombilerin dikkatini çekmeden yan odalara sığınmaya çalış.", nextRoom: "side_room" },
                { text: "Savaş pozisyonu al ve üstlerine yürü!", nextRoom: "fight_stage" }
            ]
        },
        side_room: {
            text: "Kendini yan taraftaki laboratuvar odasına atıp kapıyı kilitledin. Masanın üzerinde parıldayan bir İLK YARDIM ÇANTASI ve yedek MERMİ buldun.",
            action: () => { player.hp = Math.min(100, player.hp + 30); player.ammo += 10; updateHUD(); },
            choices: [
                { text: "Malzemeleri alıp kapıyı kırarak koridora geri dön.", nextRoom: "fight_stage" }
            ]
        },
        fight_stage: {
            text: "Zombiler kokunu aldı! D-Pad tuşlarını kullanarak hareket et. Eğer silahın varsa ATEŞ butonunu kullanarak onları etkisiz hale getir!",
            choices: [
                { text: "Zombileri temizledikten sonra alt kat merdivenlerine ilerle.", nextRoom: "stairs_down" }
            ]
        },
        stairs_down: {
            text: "Merdivenlerden aşağıya hızla iniyorsun. Binanın çıkış kapısı göründü, fakat kapının önünü devasa bir Zombi sürüsü kapatmış. Son hesaplaşma başlıyor!",
            action: () => { spawnZombies(4); },
            choices: [
                { text: "Tüm gücünle çıkış kapısını açmak için savaş!", nextRoom: "final_escape" }
            ]
        },
        final_escape: {
            text: "İnanılmaz! Hastaneden sağ çıkmayı başardın. Şehir harabeye dönmüş olsa da özgürsün. Zombitale 1. Bölüm Sonu. Naho'nun hikayesi devam edecek...",
            choices: [
                { text: "Oyunu Baştan Oyna", nextRoom: "room1", action: () => { resetGame(); } }
            ]
        }
    };

    function spawnZombies(count) {
        zombies = [];
        for(let i=0; i<count; i++) {
            zombies.push({
                x: 50 + Math.random() * 300,
                y: 50 + Math.random() * 100,
                size: 32,
                hp: 30,
                speed: 0.4 + Math.random() * 0.4
            });
        }
    }

    function resetGame() {
        player = { x: 180, y: 180, size: 32, hp: 100, hasGun: false, ammo: 0 };
        zombies = [];
        bullets = [];
        currentHistory = [];
        updateHUD();
    }

    function updateHUD() {
        document.getElementById('hp-display').innerText = `HP: ${player.hp} / 100`;
        let invText = "Envanter: Boş";
        if (player.hasGun) {
            invText = `Envanter: Tabanca [🔫] (${player.ammo} Mermi)`;
        }
        document.getElementById('inventory-display').innerText = invText;
    }

    // Geri Dönme Mekaniği Yönetimi
    function goToRoom(roomName, saveHistory = true) {
        if (saveHistory && currentRoom !== roomName) {
            currentHistory.push(currentRoom);
        }
        currentRoom = roomName;
        const room = storyData[roomName];

        if (room.action) room.action();

        document.getElementById('story-text').innerText = room.text;
        const container = document.getElementById('choices-container');
        container.innerHTML = '';

        room.choices.forEach(choice => {
            const btn = document.createElement('button');
            btn.className = 'choice-btn';
            btn.innerText = choice.text;
            btn.onclick = () => goToRoom(choice.nextRoom);
            container.appendChild(btn);
        });

        const backBtn = document.getElementById('btn-back');
        if (currentHistory.length > 0) {
            backBtn.style.display = 'inline-block';
        } else {
            backBtn.style.display = 'none';
        }
        updateHUD();
    }

    document.getElementById('btn-back').onclick = () => {
        if (currentHistory.length > 0) {
            const prevRoom = currentHistory.pop();
            goToRoom(prevRoom, false);
        }
    };

    // Matris Çizim Yardımcı Fonksiyonu
    function drawSprite(matrix, x, y, size) {
        const pixelSize = size / 12;
        for (let row = 0; row < 12; row++) {
            for (let col = 0; col < 12; col++) {
                const colorCode = matrix[row][col];
                const color = colorPalette[colorCode];
                if (color) {
                    ctx.fillStyle = color;
                    ctx.fillRect(x + (col * pixelSize), y + (row * pixelSize), pixelSize + 0.5, pixelSize + 0.5);
                }
            }
        }
    }

    // Dokunmatik Atış Sistemi
    function fireBullet() {
        if (!player.hasGun) {
            document.getElementById('story-text').innerText = "⚠️ Silahın yok! Önce etrafı arayıp bir silah bulmalısın.";
            return;
        }
        if (player.ammo <= 0) {
            document.getElementById('story-text').innerText = "⚠️ Mermin bitti! Çatışacak mühimmatın kalmadı.";
            return;
        }
        if (fireCooldown <= 0) {
            player.ammo--;
            updateHUD();
            isFiring = true;
            fireCooldown = 15; // parlama süresi

            // Karakterin baktığı yöne (varsayılan yukarı) mermi fırlat
            bullets.push({
                x: player.x + 14,
                y: player.y,
                speedY: -5
            });
        }
    }

    document.getElementById('btn-shoot').addEventListener('touchstart', (e) => {
        e.preventDefault();
        fireBullet();
    });
    document.getElementById('btn-shoot').addEventListener('click', () => {
        fireBullet();
    });

    // Kusursuz Mobil D-Pad Event Dinleyicileri (Kilitlenmeyi önler)
    function setupDpad(id, direction) {
        const btn = document.getElementById(id);

        const startAction = (e) => {
            e.preventDefault();
            keys[direction] = true;
        };

        const stopAction = (e) => {
            e.preventDefault();
            keys[direction] = false;
        };

        btn.addEventListener('touchstart', startAction);
        btn.addEventListener('touchend', stopAction);
        btn.addEventListener('touchcancel', stopAction);

        // Masaüstü testleri için fare desteği
        btn.addEventListener('mousedown', () => { keys[direction] = true; });
        btn.addEventListener('mouseup', () => { keys[direction] = false; });
        btn.addEventListener('mouseleave', () => { keys[direction] = false; });
    }

    setupDpad('btn-up', 'up');
    setupDpad('btn-down', 'down');
    setupDpad('btn-left', 'left');
    setupDpad('btn-right', 'right');

    // Klavye kontrolleri
    window.addEventListener('keydown', (e) => {
        if(e.key === "ArrowUp") keys.up = true;
        if(e.key === "ArrowDown") keys.down = true;
        if(e.key === "ArrowLeft") keys.left = true;
        if(e.key === "ArrowRight") keys.right = true;
        if(e.key === " ") fireBullet();
    });
    window.addEventListener('keyup', (e) => {
        if(e.key === "ArrowUp") keys.up = false;
        if(e.key === "ArrowDown") keys.down = false;
        if(e.key === "ArrowLeft") keys.left = false;
        if(e.key === "ArrowRight") keys.right = false;
    });

    // Oyun Döngüsü (Update & Render)
    function gameLoop() {
        // Temizleme
        ctx.fillStyle = "#0c0f1d";
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        // Atmosferik Arka Plan Çizgileri (Hastane Koridoru Efekti)
        ctx.strokeStyle = "#1e293b";
        ctx.lineWidth = 2;
        ctx.strokeRect(20, 20, canvas.width - 40, canvas.height - 40);

        // Oyuncu Hareketi ve Sınır Kontrolü
        if (keys.up && player.y > 25) player.y -= 1.5;
        if (keys.down && player.y < canvas.height - 55) player.y += 1.5;
        if (keys.left && player.x > 25) player.x -= 1.5;
        if (keys.right && player.x < canvas.width - 55) player.x += 1.5;

        if (fireCooldown > 0) {
            fireCooldown--;
            if(fireCooldown === 0) isFiring = false;
        }

        // Mermileri Güncelle ve Çiz
        bullets.forEach((bullet, bIndex) => {
            bullet.y += bullet.speedY;
            ctx.fillStyle = "#facc15";
            ctx.fillRect(bullet.x, bullet.y, 4, 10);

            // Mermi ekran dışına çıkarsa sil
            if(bullet.y < 0) bullets.splice(bIndex, 1);
        });

        // Zombileri Güncelle ve Çiz
        zombies.forEach((zombie, zIndex) => {
            // Karakteri takip etme mantığı
            let dx = player.x - zombie.x;
            let dy = player.y - zombie.y;
            let dist = Math.sqrt(dx*dx + dy*dy);

            if(dist > 5 && currentRoom !== "room1") {
                zombie.x += (dx / dist) * zombie.speed;
                zombie.y += (dy / dist) * zombie.speed;
            }

            // Mermi - Zombi Çarpışma Kontrolü
            bullets.forEach((bullet, bIndex) => {
                if(bullet.x > zombie.x && bullet.x < zombie.x + zombie.size &&
                   bullet.y > zombie.y && bullet.y < zombie.y + zombie.size) {
                    zombie.hp -= 15;
                    bullets.splice(bIndex, 1);
                    if(zombie.hp <= 0) {
                        zombies.splice(zIndex, 1);
                    }
                }
            });

            // Zombi - Oyuncu Hasar Çarpışması
            if(dist < 20) {
                player.hp -= 0.2; // Sürekli temas hasarı
                player.hp = Math.max(0, player.hp);
                updateHUD();
                if(player.hp <= 0) {
                    document.getElementById('story-text').innerText = "💀 Elendin... Karanlık seni ele geçirdi. Geri dön butonunu kullanabilir veya baştan deneyebilirsin.";
                }
            }

            // Zombiyi Çiz
            drawSprite(characterSprites.zombie, zombie.x, zombie.y, zombie.size);
        });

        // Oyuncuyu Çiz (Silah durumuna göre matris seçilir)
        let activeSprite = player.hasGun ? characterSprites.withGun : characterSprites.normal;
        drawSprite(activeSprite, player.x, player.y, player.size);

        // Ateş Parlama Efekti (Muzzle Flash)
        if(isFiring) {
            ctx.fillStyle = "#ef4444";
            ctx.beginPath();
            ctx.arc(player.x + 28, player.y + 10, 6, 0, Math.PI*2);
            ctx.fill();
        }

        requestAnimationFrame(gameLoop);
    }

    // Oyunu Başlat
    goToRoom("room1");
    gameLoop();
</script>

</body>
</html>
"""

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("🚀 Geri getirilen ve genişletilen tam sürüm index.html olarak başarıyla derlendi!")


if __name__ == "__main__":
    build_game_site()