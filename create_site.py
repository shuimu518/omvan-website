content = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>OMVAN - 智能无人配送车</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif; background: #0a0e27; color: white; }
        .container { max-width: 1200px; margin: 0 auto; padding: 0 20px; }
        header { position: fixed; top: 0; width: 100%; background: rgba(10, 14, 39, 0.95); padding: 15px 0; border-bottom: 1px solid rgba(0, 212, 255, 0.1); z-index: 1000; }
        nav { display: flex; justify-content: space-between; align-items: center; }
        .logo { font-size: 28px; font-weight: 700; background: linear-gradient(135deg, #0066ff, #00d4ff); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .nav-links { display: flex; gap: 30px; list-style: none; }
        .nav-links a { color: white; text-decoration: none; font-weight: 500; }
        .nav-links a:hover { color: #00d4ff; }
        .hero { min-height: 100vh; display: flex; align-items: center; justify-content: center; text-align: center; padding: 100px 20px; }
        .hero h1 { font-size: 72px; font-weight: 800; margin-bottom: 20px; background: linear-gradient(135deg, #fff, #00d4ff); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .hero p { font-size: 24px; color: #8892b0; margin-bottom: 40px; }
        .cta { display: inline-block; padding: 18px 40px; background: linear-gradient(135deg, #0066ff, #00d4ff); color: white; text-decoration: none; border-radius: 50px; font-weight: 600; font-size: 18px; }
        section { padding: 100px 0; }
        .section-title { font-size: 48px; font-weight: 700; text-align: center; margin-bottom: 60px; }
        .product-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(350px, 1fr)); gap: 40px; }
        .product-card { background: rgba(255, 255, 255, 0.03); border: 1px solid rgba(0, 212, 255, 0.1); border-radius: 20px; padding: 40px; }
        .product-card h3 { font-size: 28px; margin-bottom: 15px; color: #00d4ff; }
        .product-card .specs { color: #8892b0; margin-bottom: 20px; }
        .feature-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 30px; }
        .feature-item { text-align: center; padding: 40px 20px; }
        .feature-item h3 { font-size: 24px; margin-bottom: 15px; }
        .feature-item p { color: #8892b0; }
        .stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 40px; text-align: center; }
        .stat-item h3 { font-size: 56px; font-weight: 800; background: linear-gradient(135deg, #0066ff, #00d4ff); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .stat-item p { color: #8892b0; margin-top: 10px; }
        .app-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 30px; }
        .app-card { background: rgba(255, 255, 255, 0.03); border-radius: 15px; padding: 30px; }
        .app-card h4 { color: #00d4ff; margin-bottom: 10px; }
        .app-card p { color: #8892b0; font-size: 14px; }
        footer { background: #050814; padding: 60px 0 30px; border-top: 1px solid rgba(0, 212, 255, 0.1); }
        .footer-content { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 40px; margin-bottom: 40px; }
        .footer-section h4 { color: #00d4ff; margin-bottom: 20px; }
        .footer-section p, .footer-section a { color: #8892b0; text-decoration: none; line-height: 2; }
        .footer-bottom { text-align: center; padding-top: 30px; border-top: 1px solid rgba(255, 255, 255, 0.05); color: #8892b0; }
        @media (max-width: 768px) { .hero h1 { font-size: 48px; } .section-title { font-size: 36px; } }
    </style>
</head>
<body>
    <header>
        <div class="container">
            <nav>
                <div class="logo">OMVAN</div>
                <ul class="nav-links">
                    <li><a href="#products">产品中心</a></li>
                    <li><a href="#features">核心技术</a></li>
                    <li><a href="#applications">应用场景</a></li>
                    <li><a href="#contact">联系我们</a></li>
                </ul>
            </nav>
        </div>
    </header>
    <section class="hero">
        <div class="hero-content">
            <h1>OMVAN</h1>
            <p>智能无人配送车 | L4级自动驾驶 | 重新定义城市物流</p>
            <a href="#products" class="cta">探索产品</a>
        </div>
    </section>
    <section id="products">
        <div class="container">
            <h2 class="section-title">产品中心</h2>
            <div class="product-grid">
                <div class="product-card">
                    <h3>OMVAN Z5 Pro</h3>
                    <p class="specs">货箱容积 6.5m³ | 载重 800kg | 续航 150km</p>
                    <p>旗舰级城配无人车，搭载双激光雷达与多传感器融合系统，适用于快递物流、商超配送等高强度运营场景。</p>
                </div>
                <div class="product-card">
                    <h3>OMVAN Z3 Lite</h3>
                    <p class="specs">货箱容积 4.5m³ | 载重 500kg | 续航 120km</p>
                    <p>经济型配送解决方案，适合末端快递网点、社区驿站等中小规模运营场景，性价比出众。</p>
                </div>
                <div class="product-card">
                    <h3>OMVAN Z8 Max</h3>
                    <p class="specs">货箱容积 9m³ | 载重 1200kg | 续航 200km</p>
                    <p>重载版无人车，专为大件物流、冷链运输设计，支持模块化货箱配置。</p>
                </div>
            </div>
        </div>
    </section>
    <section id="features">
        <div class="container">
            <h2 class="section-title">核心技术</h2>
            <div class="feature-grid">
                <div class="feature-item">
                    <h3>🤖 L4级自动驾驶</h3>
                    <p>全栈自研算法，无需高精地图，支持复杂城市路况自主行驶</p>
                </div>
                <div class="feature-item">
                    <h3>👁️ 多传感器融合</h3>
                    <p>激光雷达+毫米波雷达+视觉系统，360°全方位感知</p>
                </div>
                <div class="feature-item">
                    <h3>⚡ 智能调度系统</h3>
                    <p>云端 Fleet Management，支持车队规模化管理与任务调度</p>
                </div>
                <div class="feature-item">
                    <h3>🔒 车规级安全</h3>
                    <p>功能安全 ISO 26262，冗余设计，多重安全保障</p>
                </div>
            </div>
        </div>
    </section>
    <section class="stats">
        <div class="container">
            <div class="stats-grid">
                <div class="stat-item"><h3>15+</h3><p>城市覆盖</p></div>
                <div class="stat-item"><h3>1000+</h3><p>运营车辆</p></div>
                <div class="stat-item"><h3>5000万+</h3><p>自动驾驶里程</p></div>
                <div class="stat-item"><h3>62%</h3><p>成本降低</p></div>
            </div>
        </div>
    </section>
    <section id="applications">
        <div class="container">
            <h2 class="section-title">应用场景</h2>
            <div class="app-grid">
                <div class="app-card"><h4>快递物流</h4><p>快递网点至驿站之间批量配送，替代人工派件</p></div>
                <div class="app-card"><h4>商超补货</h4><p>仓库到门店的标准化配送，支持冷链、常温</p></div>
                <div class="app-card"><h4>即时配送</h4><p>同城急送、外卖配送，支持多点取送</p></div>
                <div class="app-card"><h4>安防巡检</h4><p>园区、社区智能化巡逻，支持夜视与异常检测</p></div>
            </div>
        </div>
    </section>
    <footer id="contact">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h4>关于我们</h4>
                    <p>OMVAN 是一家专注于 L4 级自动驾驶城市配送的技术公司，致力于用智能无人车重塑城市物流。</p>
                </div>
                <div class="footer-section">
                    <h4>联系方式</h4>
                    <p>📧 contact@omvan.tech</p>
                    <p>📞 400-888-8888</p>
                    <p>📍 北京市朝阳区科技园</p>
                </div>
                <div class="footer-section">
                    <h4>快速链接</h4>
                    <p><a href="#products">产品中心</a></p>
                    <p><a href="#features">核心技术</a></p>
                    <p><a href="#applications">应用场景</a></p>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2026 OMVAN. All rights reserved.</p>
            </div>
        </div>
    </footer>
</body>
</html>"""

with open(r'D:\\GEO文件夹\\GEO文件夹\\Codex办公工作区\\2026-08\\omvan-website\\index.html', 'w', encoding='utf-8') as f:
    f.write(content)
print('HTML file created successfully!')
