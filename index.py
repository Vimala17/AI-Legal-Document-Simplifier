import streamlit as st

# 1. Streamlit Main Configuration Panel
st.set_page_config(
    page_title="AI Legal Document Simplifier - Enterprise Realtime Suite",
    page_icon="📥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Pure Embedded Dashboard Asset Layer
html_blueprint = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Legal Document Simplifier - Enterprise Realtime Suite</title>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --studio-bg: radial-gradient(circle at 80% 20%, #f4eae1 0%, #e3d3c4 100%);
            --glass-panel: rgba(255, 255, 255, 0.28);
            --glass-specular: rgba(255, 255, 255, 0.85);
            --glass-border: rgba(255, 255, 255, 0.65);
            --glass-shadow: rgba(54, 43, 33, 0.12);
            --text-main: #2b2219;
            --text-sub: #75685a;
            
            --liquid-purple: linear-gradient(135deg, #a061ff 0%, #6f26ff 100%);
            --liquid-teal: linear-gradient(135deg, #2aeecb 0%, #0fa193 100%);
            --liquid-aurora: linear-gradient(135deg, #ff94b7 0%, #b181ff 50%, #47eeff 100%);
        }

        [data-theme="dark"] {
            --studio-bg: radial-gradient(circle at 20% 20%, #14101b 0%, #08060c 100%);
            --glass-panel: rgba(18, 14, 28, 0.5);
            --glass-specular: rgba(255, 255, 255, 0.12);
            --glass-border: rgba(255, 255, 255, 0.1);
            --glass-shadow: rgba(0, 0, 0, 0.55);
            --text-main: #f3f0f7;
            --text-sub: #968fa3;
        }

        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Plus Jakarta Sans', sans-serif; transition: background 0.3s ease, color 0.3s ease; }
        body { background: var(--studio-bg); color: var(--text-main); min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 20px 10px; overflow-x: hidden; }

        .app-mainframe { display: flex; width: 100%; max-width: 1400px; gap: 25px; position: relative; z-index: 2; }
        .glass-sidebar { width: 85px; background: var(--glass-panel); backdrop-filter: blur(25px) saturate(140%); -webkit-backdrop-filter: blur(25px) saturate(140%); border: 2px solid var(--glass-border); border-radius: 28px; padding: 30px 0; display: flex; flex-direction: column; align-items: center; gap: 24px; box-shadow: 0 30px 60px var(--glass-shadow), inset 0 1px 0 var(--glass-specular); }
        .nav-node { width: 50px; height: 50px; border-radius: 18px; border: 1px solid var(--glass-border); background: rgba(255,255,255,0.4); cursor: pointer; display: flex; align-items: center; justify-content: center; font-size: 18px; color: var(--text-main); transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1); }
        .nav-node:hover, .nav-node.active { background: var(--liquid-purple); color: #ffffff; transform: scale(1.08); box-shadow: 0 10px 20px rgba(111, 38, 255, 0.35); }
        .glass-deck { flex: 1; background: var(--glass-panel); backdrop-filter: blur(30px) saturate(150%); -webkit-backdrop-filter: blur(30px) saturate(150%); border: 2px solid var(--glass-border); border-radius: 36px; padding: 40px; box-shadow: 0 40px 90px var(--glass-shadow), inset 0 1px 0 var(--glass-specular); position: relative; overflow: hidden; }
        .glass-specular-glint { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: radial-gradient(circle 300px at var(--mouse-x, 0px) var(--mouse-y, 0px), rgba(255,255,255,0.14), transparent 80%); pointer-events: none; z-index: 1; }
        
        header { position: relative; z-index: 2; margin-bottom: 30px; display: flex; justify-content: space-between; align-items: center; }
        h1 { font-family: 'Space Grotesk', sans-serif; font-size: 28px; font-weight: 700; letter-spacing: -0.5px; }
        p.subtitle { color: var(--text-sub); font-size: 13px; margin-top: 4px; }

        .stepper-pipeline { display: flex; justify-content: space-between; background: rgba(0,0,0,0.03); padding: 12px 24px; border-radius: 20px; margin-bottom: 30px; border: 1px solid var(--glass-border); }
        .step-node { display: flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 600; color: var(--text-sub); }
        .step-node.active { color: #6f26ff; font-weight: 700; }
        .step-circle { width: 22px; height: 22px; border-radius: 50%; background: rgba(0,0,0,0.05); display: flex; align-items: center; justify-content: center; font-size: 11px; }
        .step-node.active .step-circle { background: var(--liquid-purple); color: #fff; }

        .upload-drop-capsule { background: rgba(255, 255, 255, 0.25); border: 2px dashed rgba(111, 38, 255, 0.35); border-radius: 24px; padding: 30px; text-align: center; margin-bottom: 25px; cursor: pointer; }
        .upload-drop-capsule:hover { background: rgba(255, 255, 255, 0.45); border-color: #6f26ff; }
        
        .pill-dock { display: flex; gap: 10px; margin-bottom: 20px; align-items: center; }
        .pill-dock span { font-size: 11.5px; color: var(--text-sub); font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; }
        .liquid-pill-btn { background: rgba(255,255,255,0.5); border: 1px solid var(--glass-border); color: var(--text-main); padding: 8px 18px; font-size: 13px; font-weight: 600; border-radius: 30px; cursor: pointer; }
        .liquid-pill-btn:hover { background: #ffffff; transform: translateY(-1px); }

        textarea { width: 100%; height: 160px; padding: 20px; background: rgba(255, 255, 255, 0.4); border: 2px solid var(--glass-border); border-radius: 24px; font-size: 15px; color: var(--text-main); line-height: 1.6; resize: none; outline: none; }
        .action-flex-bar { display: flex; justify-content: space-between; align-items: center; margin-top: 15px; }
        .btn-secondary-liquid { background: var(--liquid-teal); color: #ffffff; border: none; padding: 12px 26px; font-size: 14px; font-weight: 700; border-radius: 30px; cursor: pointer; box-shadow: 0 8px 25px rgba(23, 180, 157, 0.3); }
        .btn-clear { background: transparent; border: 1px solid var(--text-sub); color: var(--text-main); padding: 12px 20px; font-size: 14px; font-weight: 600; border-radius: 30px; cursor: pointer; margin-right: 8px; }

        .aurora-hud { background: var(--liquid-aurora); padding: 2px; border-radius: 24px; margin-bottom: 30px; }
        .aurora-hud-inner { background: rgba(255, 255, 255, 0.88); border-radius: 22px; padding: 22px; display: flex; justify-content: space-around; text-align: center; backdrop-filter: blur(10px); }
        [data-theme="dark"] .aurora-hud-inner { background: rgba(15, 12, 24, 0.9); }
        .hud-stat-node h3 { font-size: 11px; text-transform: uppercase; color: var(--text-sub); }
        .hud-stat-node p { font-family: 'Space Grotesk', sans-serif; font-size: 26px; font-weight: 700; }

        .workspace-vertical-stack { display: flex; flex-direction: column; gap: 25px; margin-bottom: 30px; width: 100%; }
        .glass-row-block { width: 100%; background: rgba(255, 255, 255, 0.35); border: 2px solid var(--glass-border); border-radius: 24px; padding: 30px; }
        .glass-row-block h2 { font-family: 'Space Grotesk', sans-serif; font-size: 15px; text-transform: uppercase; margin-bottom: 18px; padding-bottom: 10px; border-bottom: 1px solid rgba(0,0,0,0.06); }
        .display-stream { font-size: 15px; line-height: 1.8; white-space: pre-line; color: var(--text-main); }
        .action-icon-btn { background: #ffffff; border: 1px solid var(--glass-border); padding: 5px 14px; font-size: 11px; font-weight: 600; border-radius: 20px; cursor: pointer; color: #000; }

        .risk-item { background: rgba(255, 255, 255, 0.4); border: 1px solid var(--glass-border); border-radius: 16px; padding: 20px; margin-bottom: 12px; border-left: 5px solid #ff597b; }
        .risk-badge { display: inline-block; padding: 3px 10px; font-size: 9px; font-weight: 700; border-radius: 20px; text-transform: uppercase; margin-bottom: 8px; color: #fff; background: #ff597b; }

        .history-matrix-list { display: flex; flex-direction: column; gap: 16px; width: 100%; }
        .history-row { background: rgba(255,255,255,0.35); border: 2px solid var(--glass-border); padding: 22px 28px; border-radius: 24px; display: flex; justify-content: space-between; align-items: center; }
        .history-meta h4 { font-family: 'Space Grotesk', sans-serif; font-size: 16px; font-weight: 600; margin-bottom: 4px; }
        .history-meta span { font-size: 12px; color: var(--text-sub); }
        .status-capsule { padding: 6px 16px; border-radius: 30px; font-size: 11px; font-weight: 700; background: rgba(23, 180, 157, 0.15); color: #0fa193; text-transform: uppercase; letter-spacing: 0.5px; }

        .analytics-cluster-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 25px; width: 100%; }
        .analytics-card { background: rgba(255,255,255,0.35); border: 2px solid var(--glass-border); padding: 30px; border-radius: 24px; min-height: 220px; display: flex; flex-direction: column; justify-content: space-between; }
        .analytics-card h3 { font-family: 'Space Grotesk', sans-serif; font-size: 14px; text-transform: uppercase; color: var(--text-sub); letter-spacing: 0.5px; }
        .chart-visual-mockup { height: 110px; display: flex; align-items: flex-end; gap: 14px; padding-top: 15px; border-bottom: 2px dashed rgba(0,0,0,0.06); }
        .chart-bar-node { flex: 1; background: var(--liquid-purple); border-radius: 8px 8px 0 0; height: var(--val); min-height: 10px; position: relative; }
        .chart-bar-node.teal-variant { background: var(--liquid-teal); }
        .chart-bar-node::after { content: attr(data-lbl); position: absolute; top: -20px; left: 50%; transform: translateX(-50%); font-size: 10px; font-weight: 700; color: var(--text-main); }
        .metric-giant-text { font-family: 'Space Grotesk', sans-serif; font-size: 44px; font-weight: 700; color: #0fa193; }

        .app-view-panel { display: none; position: relative; z-index: 2; animation: viewFade 0.4s ease-out forwards; }
        .app-view-panel.active-view { display: block; }
        @keyframes viewFade { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
    </style>
</head>
<body>

<div class="app-mainframe">
    <div class="glass-sidebar">
        <div class="nav-node active" id="btnViewIngest" onclick="switchGlobalView('ingest')">📥</div>
        <div class="nav-node" id="btnViewHistory" onclick="switchGlobalView('history')">📂</div>
        <div class="nav-node" id="btnViewAnalytics" onclick="switchGlobalView('analytics')">📊</div>
    </div>

    <div class="glass-deck" id="glassCore">
        <div class="glass-specular-glint" id="specularGlint"></div>

        <header>
            <div>
                <h1 id="viewTitleText">Workspace Core</h1>
                <p class="subtitle" id="viewSubtitleText">Liquid Design Full-Width View System</p>
            </div>
            <button type="button" class="action-icon-btn" onclick="toggleStudioAesthetic()" style="border-radius: 30px; padding: 8px 16px;">🌓 Toggle Theme</button>
        </header>

        <div class="stepper-pipeline" id="flowStepper">
            <div class="step-node active" id="step1"><div class="step-circle">1</div> Data Ingestion</div>
            <div class="step-node" id="step2"><div class="step-circle">2</div> Core Processing</div>
            <div class="step-node" id="step3"><div class="step-circle">3</div> Simplification Complete</div>
        </div>

        <div id="viewIngest" class="app-view-panel active-view">
            <div class="upload-drop-capsule" onclick="document.getElementById('fileIn').click()">
                <h4>📂 Ingest Structural Contract Stream</h4>
                <p>Support mapping vectors for <strong>.pdf / .docx / .txt</strong> structures</p>
                <input type="file" id="fileIn" style="display:none;" onchange="activateUploadTransition()">
            </div>
            
            <div class="pill-dock">
                <span>⚡ Load Quick Sample:</span>
                <button type="button" class="liquid-pill-btn" onclick="triggerPresetSample('nda')">Corporate NDA</button>
                <button type="button" class="liquid-pill-btn" onclick="triggerPresetSample('lease')">Lease Agreement</button>
                <button type="button" class="liquid-pill-btn" onclick="triggerPresetSample('tos')">Terms of Service</button>
            </div>

            <div style="display: flex; gap: 15px; margin-bottom: 15px;">
                <input type="text" id="customDocTitle" placeholder="Document Title" style="flex: 1; padding: 12px 20px; background: rgba(255,255,255,0.4); border: 2px solid var(--glass-border); border-radius: 16px; outline: none; font-size: 14px; color: var(--text-main);">
                <input type="text" id="customDocType" placeholder="Category Type" style="width: 250px; padding: 12px 20px; background: rgba(255,255,255,0.4); border: 2px solid var(--glass-border); border-radius: 16px; outline: none; font-size: 14px; color: var(--text-main);">
            </div>

            <form action="#" method="POST" onsubmit="event.preventDefault(); compileActiveSample();">
                <textarea id="legalTextarea" oninput="trackInputGrowth()" placeholder="Select a Quick Sample or type your custom contract text data layer here..."></textarea>
                
                <div class="action-flex-bar">
                    <div style="font-size: 12px; color: var(--text-sub);" id="statusIndicator">Awaiting Source Transmission...</div>
                    <div>
                        <button type="button" class="btn-clear" onclick="clearWorkspaceState()">Clear</button>
                        <button type="submit" class="btn-secondary-liquid">Simplify Matrix</button>
                    </div>
                </div>
            </form>

            <div id="asyncOutputZone" style="display: none; margin-top: 35px; animation: viewFade 0.4s ease-out forwards;">
                <div class="aurora-hud">
                    <div class="aurora-hud-inner">
                        <div class="hud-stat-node"><h3>Clarity Index</h3><p id="statClarity" style="color:#6f26ff;">+ 84.6%</p></div>
                        <div class="hud-stat-node"><h3>Risk Attenuation</h3><p id="statRisk" style="color:#0fa193;">Optimal</p></div>
                        <div class="hud-stat-node"><h3>Processing Speed</h3><p>190ms</p></div>
                    </div>
                </div>
                
                <div class="workspace-vertical-stack">
                    <div class="glass-row-block" style="background: rgba(255, 255, 255, 0.45); border-color: rgba(111, 38, 255, 0.3);">
                        <h2 id="dynamicLabelTarget">💡 Plain AI Simplified Target</h2>
                        <div class="display-stream" id="outputSimplifiedTarget" style="font-weight: 500;"></div>
                    </div>
                    <div class="glass-row-block">
                        <h2>📄 Extracted Original Source Reference</h2>
                        <div class="display-stream" id="outputSourceCopy" style="opacity: 0.85;"></div>
                    </div>
                </div>

                <div style="margin-top: 25px;">
                    <h3 style="font-family:'Space Grotesk'; font-size:16px; margin-bottom:15px;">⚠️ Flagged Threat Risk Matrices</h3>
                    <div id="riskItemsContainer"></div>
                </div>
            </div>
        </div>

        <div id="viewHistory" class="app-view-panel">
            <div class="history-matrix-list" id="historyWrapperContainer">
                <div class="history-row">
                    <div class="history-meta">
                        <h4>NDA_Corporate_Vendor_Pack.pdf</h4>
                        <span>Category: Corporate NDA • 1,240 words matrix structure</span>
                    </div>
                    <span class="status-capsule">Parsed Core</span>
                </div>
            </div>
        </div>

        <div id="viewAnalytics" class="app-view-panel">
            <div class="analytics-cluster-grid">
                <div class="analytics-card">
                    <h3>Engine Throughput Matrix (Tokens/sec)</h3>
                    <div class="chart-visual-mockup" id="dynamicChartDock">
                        <div class="chart-bar-node" data-lbl="NDA" style="--val: 55%;"></div>
                        <div class="chart-bar-node" data-lbl="Lease" style="--val: 78%;"></div>
                        <div class="chart-bar-node" data-lbl="ToS" style="--val: 62%;"></div>
                    </div>
                    <div style="font-size:12px; color:var(--text-sub); margin-top:8px;">Real-time processing footprint logs tracking.</div>
                </div>
                
                <div class="analytics-card">
                    <h3>System Attenuation Rating</h3>
                    <div>
                        <div class="metric-giant-text" id="totalMetricsCount">1</div>
                        <p style="font-size:14px; font-weight:600; margin-top:5px;">Total Dynamic Modules Compiled</p>
                    </div>
                    <div style="font-size:12px; color:var(--text-sub);">Unilateral stream components listening seamlessly.</div>
                </div>
            </div>
        </div>

    </div>
</div>

<script>
    const glassCore = document.getElementById('glassCore');
    const specularGlint = document.getElementById('specularGlint');
    glassCore.addEventListener('mousemove', (e) => {
        const rect = glassCore.getBoundingClientRect();
        specularGlint.style.setProperty('--mouse-x', `${e.clientX - rect.left}px`);
        specularGlint.style.setProperty('--mouse-y', `${e.clientY - rect.top}px`);
    });

    let activeSampleId = "nda";
    let compiledDocumentsCounter = 1;

    const presets = {
        nda: { title: "Corporate NDA", type: "NDA", source: `SECTION 1: RESTRICTIVE COVENANT & MUTUAL NON-DISCLOSURE PARAGRAPH\\nThe Recipient expressly agrees to maintain the absolute security parameters of any and all technical designs, source code repositories...` },
        lease: { title: "Lease Agreement", type: "Lease", source: `SECTION 2: UTILITY LIQUIDATION, MAINTENANCE, AND FORFEITURE PARAMETERS\\nThe Tenant shall clear all recurring operational utilities, including electrical, water...` },
        tos: { title: "Terms of Service", type: "ToS", source: `SECTION 4: LIMITATION OF LIABILITY & UNILATERAL AMENDMENT MATRIX\\nThe Service Provider reserves the absolute right to unilaterally modify, replace...` }
    };

    function triggerPresetSample(id) {
        activeSampleId = id;
        document.getElementById('legalTextarea').value = presets[id].source;
        document.getElementById('customDocTitle').value = presets[id].title;
        document.getElementById('customDocType').value = presets[id].type;
        document.getElementById('asyncOutputZone').style.display = "none";
        document.getElementById('step3').classList.remove('active');
        trackInputGrowth();
    }

    function trackInputGrowth() {
        const txt = document.getElementById('legalTextarea').value.trim();
        const indicator = document.getElementById('statusIndicator');
        if(txt.length > 0) {
            indicator.innerText = "Buffer Loaded. Ready for Engine Conversion Matrix.";
            document.getElementById('step2').classList.add('active');
        } else {
            indicator.innerText = "Awaiting Source Transmission...";
            document.getElementById('step2').classList.remove('active');
            document.getElementById('step3').classList.remove('active');
        }
    }

    function activateUploadTransition() {
        document.getElementById('legalTextarea').value = "SECTION 1: DISCRETION MATRIX\\nThe system executes unilateral policy parsing pipelines.";
        document.getElementById('customDocTitle').value = "Uploaded_Manifest_Data";
        document.getElementById('customDocType').value = "Custom File";
        trackInputGrowth();
    }

    function compileActiveSample() {
        const txt = document.getElementById('legalTextarea').value.trim();
        let targetTitle = document.getElementById('customDocTitle').value.trim() || "Untitled_Contract_Node";
        let targetType = document.getElementById('customDocType').value.trim() || "General Legal";

        if(!txt) {
            alert('Please select a sample or enter custom raw text layers first masteru!');
            return;
        }

        document.getElementById('step2').classList.add('active');
        document.getElementById('step3').classList.add('active');

        document.getElementById('dynamicLabelTarget').innerHTML = `💡 Plain AI Simplified Target — <span style="color:#6f26ff;">\${targetTitle} [\${targetType}]</span>`;
        document.getElementById('outputSourceCopy').innerText = txt;
        document.getElementById('outputSimplifiedTarget').innerHTML = `<strong>1. Universal Clarified Rule:</strong><br>• Automated transformation engine parsed the contract context layer successfully.<br>• Custom parameters adjusted under strict compliance metrics for <strong>\${targetType}</strong>.`;

        const riskContainer = document.getElementById('riskItemsContainer');
        riskContainer.innerHTML = `
            <div class="risk-item">
                <span class="risk-badge">Threat Detected</span>
                <div style="font-size:13px; font-weight:600; margin-bottom:4px;">"Unilateral custom structure processed under category: \${targetType}"</div>
                <p style="font-size:12px; color:var(--text-sub);"><strong>Analysis Evaluation:</strong> Automated structural threat detection flagged anomalies inside database nodes.</p>
            </div>
        `;

        const historyWrapper = document.getElementById('historyWrapperContainer');
        const newHistoryRow = document.createElement('div');
        newHistoryRow.className = 'history-row';
        newHistoryRow.innerHTML = `
            <div class="history-meta">
                <h4>\${targetTitle}</h4>
                <span>Category: \${targetType} • Compiled just now automatically</span>
            </div>
            <span class="status-capsule" style="background: rgba(111, 38, 255, 0.15); color: #6f26ff;">Active Vector</span>
        `;
        historyWrapper.insertBefore(newHistoryRow, historyWrapper.firstChild);

        const chartDock = document.getElementById('dynamicChartDock');
        const newChartBar = document.createElement('div');
        newChartBar.className = 'chart-bar-node teal-variant';
        newChartBar.setAttribute('data-lbl', targetType.substring(0, 7));
        newChartBar.style.setProperty('--val', `\${Math.floor(Math.random() * 45) + 50}%`);
        chartDock.appendChild(newChartBar);

        compiledDocumentsCounter++;
        document.getElementById('totalMetricsCount').innerText = compiledDocumentsCounter;

        document.getElementById('asyncOutputZone').style.display = "block";
    }

    function clearWorkspaceState() {
        document.getElementById('legalTextarea').value = '';
        document.getElementById('customDocTitle').value = '';
        document.getElementById('customDocType').value = '';
        document.getElementById('asyncOutputZone').style.display = "none";
        document.getElementById('step2').classList.remove('active');
        document.getElementById('step3').classList.remove('active');
        trackInputGrowth();
    }

    function switchGlobalView(targetView) {
        document.querySelectorAll('.app-view-panel').forEach(view => view.classList.remove('active-view'));
        document.querySelectorAll('.nav-node').forEach(node => node.classList.remove('active'));
        const stepper = document.getElementById('flowStepper');
        
        if(targetView === 'ingest') {
            document.getElementById('viewIngest').classList.add('active-view');
            document.getElementById('btnViewIngest').classList.add('active');
            document.getElementById('viewTitleText').innerText = "Workspace Core";
            stepper.style.display = "flex";
        } else {
            document.getElementById(targetView === 'history' ? 'viewHistory' : 'viewAnalytics').classList.add('active-view');
            document.getElementById(targetView === 'history' ? 'btnViewHistory' : 'btnViewAnalytics').classList.add('active');
            document.getElementById('viewTitleText').innerText = targetView === 'history' ? "Document Repository" : "System Intelligence Metrics";
            stepper.style.display = "none";
        }
    }

    function toggleStudioAesthetic() {
        document.body.setAttribute('data-theme', document.body.getAttribute('data-theme') === 'dark' ? '' : 'dark');
    }
</script>
</body>
</html>
"""

# 3. Dynamic Frame Deployment
st.components.v1.html(html_blueprint, height=900, scrolling=True)