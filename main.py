<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>Modern Vibe OOTD</title>
    <style>
        /* 1. 기본 스타일 리셋 및 폰트 설정 */
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Segoe UI', Roboto, sans-serif; 
            color: #fff;
            overflow: hidden; /* 배경 애니메이션을 위해 스크롤 방지 */
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        /* 2. 화려한 움직이는 그라데이션 배경 */
        body {
            background: linear-gradient(-45deg, #ee7752, #e73c7e, #23a6d5, #23d5ab);
            background-size: 400% 400%;
            animation: gradientMove 15s ease infinite;
        }

        @keyframes gradientMove {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* 3. 메인 카드 컨테이너 */
        .card {
            background: rgba(255, 255, 255, 0.1); /* 투명한 유리 느낌(Glassmorphism) */
            backdrop-filter: blur(15px);
            border: 1px solid rgba(255, 255, 255, 0.2);
            padding: 3rem;
            border-radius: 30px;
            text-align: center;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
            transform: translateY(20px);
            opacity: 0;
            animation: slideUp 1s ease forwards;
        }

        @keyframes slideUp {
            to { transform: translateY(0); opacity: 1; }
        }

        h1 { font-weight: 300; letter-spacing: 2px; margin-bottom: 2rem; }

        .item-group { margin-bottom: 1.5rem; }
        .label { font-size: 0.8rem; text-transform: uppercase; opacity: 0.7; margin-bottom: 0.5rem; }
        .value { font-size: 1.5rem; font-weight: 600; }

        /* 추천 버튼 스타일 */
        button {
            margin-top: 2rem;
            padding: 1rem 2.5rem;
            border: none;
            border-radius: 50px;
            background: #fff;
            color: #333;
            font-weight: bold;
            cursor: pointer;
            transition: 0.3s;
        }
        button:hover { transform: scale(1.05); box-shadow: 0 10px 20px rgba(0,0,0,0.2); }
    </style>
</head>
<body>

    <div class="card">
        <h1>OOTD GUIDE</h1>
        
        <div class="item-group">
            <p class="label">Top</p>
            <p class="value" id="top">-</p>
        </div>
        <div class="item-group">
            <p class="label">Bottom</p>
            <p class="value" id="bottom">-</p>
        </div>
        <div class="item-group">
            <p class="label">Accessory</p>
            <p class="value" id="acc">-</p>
        </div>

        <button onclick="recommend()">Get Recommendation</button>
    </div>

    <script>
        // 간단한 추천 데이터
        const tops = ["Oversized White Shirt", "Charcoal Cashmere Knit", "Black Minimal Blazer"];
        const bottoms = ["Straight Fit Denim", "Wide Wool Trousers", "Clean Beige Chinos"];
        const accs = ["Silver Chain Necklace", "Minimalist Leather Watch", "Black Beanie"];

        function recommend() {
            // 랜덤으로 선택하는 로직
            document.getElementById('top').innerText = tops[Math.floor(Math.random() * tops.length)];
            document.getElementById('bottom').innerText = bottoms[Math.floor(Math.random() * bottoms.length)];
            document.getElementById('acc').innerText = accs[Math.floor(Math.random() * accs.length)];
        }
    </script>

</body>
</html>
