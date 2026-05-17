import os


def build_game_site():
    html_content = """<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
    <title>Zombitale: Survival RPG</title>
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
            max-width: 420px;
            height: 100%;
            max-height: 100dvh;
            background-color: #000000;
            display: flex;
            flex-direction: column;
            position: relative;
            border: 2px solid #1e293b;
        }
        /* Canvas Bölümü */
        #viewport {
            flex: 1.2;
            position: relative;
            background-color: #080a14;
            display: flex;
            justify-content: center;
            align-items: center;
            overflow: hidden;
            border-bottom: 3px solid #ff0055;
        }
        canvas {
            display: block;
            image-rendering: pixelated;
            width: 100%;
            height: 100%;
            max-height: 100%;
        }
        #hud {
            position: absolute;
            top: 8px;
            left: 8px;
            right: 8px;
            display: flex;
            justify-content: space-between;
            font-size: 13px;
            color: #ff3366;
            text-shadow: 2px 2px #000;
            font-weight: bold;
            z-index: 10;
            pointer-events: none;
        }
        #inventory-display {
            background: rgba(0, 0, 0, 0.8);
            padding: 2px 6px;
            border: 1px solid #ff0055;
            color: #00ffcc;
            font-size: 11px;
            border-radius: 4px;
        }
        /* Hikaye ve Seçenek Paneli (Kesinlikle dışarı taşmaz) */
        #story-panel {
            flex: 0.9;
            background-color: #000000;
            border-bottom: 2px solid #1e293b;
            padding: 10px;
            display: flex;
            flex-direction: column;
            justify-content: flex-start;
            gap: 6px;
            overflow: hidden;
        }
        #text-wrapper {
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .back-btn {
            background: #111;
            color: #ff0055;
            border: 1px solid #ff0055;
            padding: 4px 8px;
            font-size: 11px;
            border-radius: 4px;
            cursor: pointer;
            font-weight: bold;
        }
        #story-text {
            font-size: 13px;
            line-height: 1.4;
            color: #00ffcc;
            font-weight: bold;
        }
        #choices-container {
            display: flex;
            flex-direction: column;
            gap: 5px;
            overflow-y: auto;
        }
        .choice-btn {
            background: #0d1117;
            color: #ffffff;
            border: 1.5px solid #30363d;
            padding: 8px 10px;
            border-radius: 6px;
            cursor: pointer;
            font-family: inherit;
            font-size: 12px;
            text-align: left;
            width: 100%;
            transition: all 0.1s;
        }
        .choice-btn:active {
            background: #ff0055;
            color: #000000;
            border-color: #ffffff;
        }
        /* Alt Kontrol Paneli */
        #controls-panel {
            flex: 0.9;
            background-color: #050505;
            padding: 8px 12px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            min-height: 115px;
        }
        .dpad {
            display: grid;
            grid-template-columns: repeat(3, 42px);
            grid-template-rows: repeat(3, 42px);
            gap: 4px;
        }
        .dpad-btn {
            background: #161b22;
            border: 1.5px solid #30363d;
            color: white;
            border-radius: 6px;
            display: flex;
            justify-content: center;
            align-items: center;
            font-size: 16px;
            font-weight: bold;
        }
        .dpad-btn:active {
            background: #00ffcc;
            color: black;
            border-color: #fff;
        }
        #btn-up { grid-column: 2; grid-row: 1; }
        #btn-left { grid-column: 1; grid-row: 2; }
        #btn-right { grid-column: 3; grid-row: 2; }
        #btn-down { grid-column: 2; grid-row: 3; }

        .action-group {
            display: flex;
            justify-content: center;
            align-items: center;
            padding-right: 10px;
        }
        .action-btn {
            width: 72px;
            height: 72px;
            border-radius: 50%;
            border: 3px solid #ff0055;
            background: #1a000c;
            color: #ff0055;
            font-size: 14px;
            font-weight: bold;
            font-family: inherit;
            display: flex;
            justify-content: center;
            align-items: center;
            box-shadow: 0 3px #000;
        }
        .action-btn:active {
            background: #ff0055;
            color: #000;
            transform: translateY(2px);
            box-shadow: 0 1px #000;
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
        <div id="text-wrapper">
            <button class="back-btn" id="btn-back" style="display:none;">GERİ</button>
            <div id="story-text">Yükleniyor...</div>
        </div>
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

    canvas.width = 400;
    canvas.height = 400;

    // Renk Paleti
    const colorPalette = {
        0: null,
        1: '#1f2937', // Saç/Kask
        2: '#fed7aa', // Ten
        3: '#000000', // Gözler
        4: '#4b5563', // Ceket
        5: '#ef4444', // Detay/Kırmızı
        6: '#111827', // Ayakkabı
        7: '#9ca3af', // Silah Metali
        8: '#15803d', // Zombi Kafa
        9: '#b91c1c', // Zombi Göz
        10: '#064e3b' // Zombi Kıyafet
    };

    // Karakter Çizim Matrisleri (12x12)
    const sprites = {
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

    // Global Değişkenler
    let player = { x: 180, y: 250, size: 32, hp: 100, hasGun: false, ammo: 0 };
    let zombies = [];
    let bullets = [];
    let currentRoom = "room1";
    let isFiring = false;
    let fireCooldown = 0;
    let currentHistory = [];
    let keys = { up: false, down: false, left: false, right: false };

    // Harita Yapıları
    const maps = {
        room1: { walls: [] },
        search_drawer: { walls: [] },
        corridor_start: { walls: [{x:0, y:120, w:140, h:20}, {x:260, y:120, w:140, h:20}] },
        side_room: { walls: [] },
        stairs_down: { walls: [{x:0, y:0, w:400, h:40}] }
    };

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
            action: () => { player.hasGun = true; player.ammo += 10; updateHUD(); },
            choices: [
                { text: "Silahını hazırla ve koridora çık.", nextRoom: "corridor_start" }
            ]
        },
        corridor_start: {
            text: "Koridor zifiri karanlık. Yerde taze kan izleri var. İleride iki zombi ağır adımlarla sana dönüyor! Hepsini vurup temizle!",
            action: () => { spawnZombies(2, 0.5); player.x = 180; player.y = 300; },
            choices: [], // Boş çünkü zombiler ölünce buton tetiklenecek
            onClear: () => {
                storyData.corridor_start.text = "Harika! Koridordaki tehlikeyi temizledin. İleride bir laboratuvar odası ve aşağı inen merdivenler var.";
                setDynamicChoices([
                    { text: "Laboratuvar odasına girip mühimmat ara.", nextRoom: "side_room" },
                    { text: "Hızla alt kat merdivenlerine doğru ilerle.", nextRoom: "stairs_down" }
                ]);
            }
        },
        side_room: {
            text: "Laboratuvara girdin. Masanın üzerinde parıldayan bir İLK YARDIM ÇANTASI ve yedek ŞARJÖR buldun. Yaralarını sardın.",
            action: () => { player.hp = Math.min(100, player.hp + 40); player.ammo += 12; updateHUD(); },
            choices: [
                { text: "Malzemeleri kuşanıp merdivenlere doğru yönel.", nextRoom: "stairs_down" }
            ]
        },
        stairs_down: {
            text: "Aşağı kata indin. Binanın çıkış kapısı göründü! Fakat kapının önünü 4 adet aç zombi kapatmış. Buradan çıkmak için son kurşununa kadar savaş!",
            action: () => { spawnZombies(4, 0.7); player.x = 180; player.y = 320; },
            choices: [],
            onClear: () => {
                storyData.stairs_down.text = "İnanılmaz! Bütün zombileri saf dışı bıraktın ve çıkış kapısının kilidini kırdın.";
                setDynamicChoices([
                    { text: "Kapıyı aç ve hastaneden dışarı kaç!", nextRoom: "final_escape" }
                ]);
            }
        },
        final_escape: {
            text: "Hastaneden sağ çıkmayı başardın! Dışarıda gece serinliği var, şehir harabeye dönmüş olsa da hayattasın. Zombitale 1. Bölüm Bitti. Hikaye devam edecek...",
            choices: [
                { text: "Oyunu Yeniden Başlat", nextRoom: "room1", action: () => { resetGame(); } }
            ]
        }
    };

    function spawnZombies(count, speed) {
        zombies = [];
        for(let i=0; i<count; i++) {
            zombies.push({
                x: 40 + (i * 80),
                y: 60 + Math.random() * 50,
                size: 32,
                hp: 30,
                speed: speed
            });
        }
    }

    function resetGame() {
        player = { x: 180, y: 250, size: 32, hp: 100, hasGun: false, ammo: 0 };
        zombies = [];
        bullets = [];
        currentHistory = [];
        storyData.corridor_start.text = "Koridor zifiri karanlık. Yerde taze kan izleri var. İleride iki zombi ağır adımlarla sana dönüyor! Hepsini vurup temizle!";
        storyData.stairs_down.text = "Aşağı kata indin. Binanın çıkış kapısı göründü! Fakat kapının önünü 4 adet aç zombi kapatmış. Buradan çıkmak için son kurşununa kadar savaş!";
        updateHUD();
    }

    function updateHUD() {
        document.getElementById('hp-display').innerText = `HP: ${Math.floor(player.hp)} / 100`;
        document.getElementById('inventory-display').innerText = player.hasGun ? `Tabanca [🔫] (${player.ammo} Mermi)` : "Envanter: Boş";
    }

    function setDynamicChoices(choicesArray) {
        const container = document.getElementById('choices-container');
        container.innerHTML = '';
        choicesArray.forEach(choice => {
            const btn = document.createElement('button');
            btn.className = 'choice-btn';
            btn.innerText = choice.text;
            btn.onclick = () => goToRoom(choice.nextRoom);
            container.appendChild(btn);
        });
    }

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

        if (room.choices && room.choices.length > 0) {
            room.choices.forEach(choice => {
                const btn = document.createElement('button');
                btn.className = 'choice-btn';
                btn.innerText = choice.text;
                btn.onclick = () => {
                    if (choice.action) choice.action();
                    goToRoom(choice.nextRoom);
                };
                container.appendChild(btn);
            });
        }

        // Eğer odanın özel bir düşman temizleme fonksiyonu varsa tetikle
        if ((roomName === "corridor_start" || roomName === "stairs_down") && zombies.length === 0) {
            if (room.onClear) room.onClear();
        }

        const backBtn = document.getElementById('btn-back');
        backBtn.style.display = currentHistory.length > 0 ? 'inline-block' : 'none';
        updateHUD();
    }

    document.getElementById('btn-back').onclick = () => {
        if (currentHistory.length > 0) {
            zombies = []; // Geri dönüldüğünde eski canavarları temizle
            const prevRoom = currentHistory.pop();
            goToRoom(prevRoom, false);
        }
    };

    function drawSprite(matrix, x, y, size) {
        const pixelSize = size / 12;
        for (let row = 0; row < 12; row++) {
            for (let col = 0; col < 12; col++) {
                const colorCode = matrix[row][col];
                const color = colorPalette[colorCode];
                if (color) {
                    ctx.fillStyle = color;
                    ctx.fillRect(x + (col * pixelSize), y + (row * pixelSize), pixelSize + 0.4, pixelSize + 0.4);
                }
            }
        }
    }

    function fireBullet() {
        if (!player.hasGun) {
            document.getElementById('story-text').innerText = "⚠️ Elinde silah yok! Etrafı arayıp bir tabanca bulmalısın.";
            return;
        }
        if (player.ammo <= 0) {
            document.getElementById('story-text').innerText = "⚠️ Şarjörün boş! Mermin bitti.";
            return;
        }
        if (fireCooldown <= 0) {
            player.ammo--;
            updateHUD();
            isFiring = true;
            fireCooldown = 10;
            bullets.push({ x: player.x + 14, y: player.y, speedY: -6 });
        }
    }

    // Dokunmatik ve Tıklama Dinleyicileri
    document.getElementById('btn-shoot').addEventListener('touchstart', (e) => { e.preventDefault(); fireBullet(); });
    document.getElementById('btn-shoot').addEventListener('click', fireBullet);

    function setupDpad(id, direction) {
        const btn = document.getElementById(id);
        const start = (e) => { e.preventDefault(); keys[direction] = true; };
        const stop = (e) => { e.preventDefault(); keys[direction] = false; };

        btn.addEventListener('touchstart', start);
        btn.addEventListener('touchend', stop);
        btn.addEventListener('touchcancel', stop);
        btn.addEventListener('mousedown', () => keys[direction] = true);
        btn.addEventListener('mouseup', () => keys[direction] = false);
        btn.addEventListener('mouseleave', () => keys[direction] = false);
    }
    setupDpad('btn-up', 'up'); setupDpad('btn-down', 'down');
    setupDpad('btn-left', 'left'); setupDpad('btn-right', 'right');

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

    // Oyun Ana Döngüsü
    function gameLoop() {
        ctx.fillStyle = "#05070f";
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        // Harita Duvarlarını Çiz ve Sınırla
        ctx.fillStyle = "#1e293b";
        const currentMap = maps[currentRoom] || { walls: [] };
        currentMap.walls.forEach(wall => {
            ctx.fillRect(wall.x, wall.y, wall.w, wall.h);
        });

        // Oyuncu Hareketi ve Duvar Çarpışması Kontrolü
        let nextX = player.x;
        let nextY = player.y;
        if (keys.up) nextY -= 1.8;
        if (keys.down) nextY += 1.8;
        if (keys.left) nextX -= 1.8;
        if (keys.right) nextX += 1.8;

        // Ekran Sınırları Kontrolü
        if(nextX >= 10 && nextX <= canvas.width - 42) player.x = nextX;
        if(nextY >= 10 && nextY <= canvas.height - 42) player.y = nextY;

        // Duvar Çarpışma Bloklaması
        currentMap.walls.forEach(wall => {
            if (player.x < wall.x + wall.w && player.x + player.size > wall.x &&
                player.y < wall.y + wall.h && player.y + player.size > wall.y) {
                player.y += 2; // duvardan geri it
            }
        });

        if (fireCooldown > 0) {
            fireCooldown--;
            if(fireCooldown === 0) isFiring = false;
        }

        // Mermileri Güncelle ve Çiz
        bullets.forEach((bullet, bIndex) => {
            bullet.y += bullet.speedY;
            ctx.fillStyle = "#facc15";
            ctx.fillRect(bullet.x, bullet.y, 4, 10);
            if(bullet.y < 0) bullets.splice(bIndex, 1);
        });

        // Zombileri Güncelle ve Çiz
        zombies.forEach((zombie, zIndex) => {
            let dx = player.x - zombie.x;
            let dy = player.y - zombie.y;
            let dist = Math.sqrt(dx*dx + dy*dy);

            // Zombi Yapay Zekası Takip Mekaniği
            if(dist > 2 && player.hp > 0) {
                zombie.x += (dx / dist) * zombie.speed;
                zombie.y += (dy / dist) * zombie.speed;
            }

            // Mermi İsabet Kontrolü
            bullets.forEach((bullet, bIndex) => {
                if(bullet.x > zombie.x && bullet.x < zombie.x + zombie.size &&
                   bullet.y > zombie.y && bullet.y < zombie.y + zombie.size) {
                    zombie.hp -= 15;
                    bullets.splice(bIndex, 1);
                    if(zombie.hp <= 0) {
                        zombies.splice(zIndex, 1);
                        // Eğer odadaki tüm zombiler temizlendiyse butonları tetikle
                        if(zombies.length === 0 && storyData[currentRoom].onClear) {
                            storyData[currentRoom].onClear();
                        }
                    }
                }
            });

            // Oyuncunun Hasar Alması
            if(dist < 22 && player.hp > 0) {
                player.hp -= 0.25;
                updateHUD();
                if(player.hp <= 0) {
                    player.hp = 0;
                    document.getElementById('story-text').innerText = "💀 Elendin... Karanlık seni ele geçirdi. 'GERİ' butonuna basarak odayı tekrar deneyebilirsin.";
                }
            }

            drawSprite(sprites.zombie, zombie.x, zombie.y, zombie.size);
        });

        // Oyuncuyu Ekrana Çiz
        if (player.hp > 0) {
            let pSprite = player.hasGun ? sprites.withGun : sprites.normal;
            drawSprite(pSprite, player.x, player.y, player.size);

            // Ateş Etme Parlama Efekti
            if(isFiring) {
                ctx.fillStyle = "#ff0055";
                ctx.beginPath();
                ctx.arc(player.x + 29, player.y + 20, 6, 0, Math.PI * 2);
                ctx.fill();
            }
        } else {
            // Elenme Durumu Çizimi (Kırmızı Haç/Mezar taşı efekti)
            ctx.fillStyle = "#ef4444";
            ctx.fillRect(player.x + 12, player.y, 8, 32);
            ctx.fillRect(player.x, player.y + 10, 32, 8);
        }

        requestAnimationFrame(gameLoop);
    }

    // İlk Başlatma
    goToRoom("room1");
    gameLoop();
</script>

</body>
</html>
"""

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("🚀 Yenilenen tam ekran ve dinamik oynanışlı index.html derlendi!")


if __name__ == "__main__":
    build_game_site()