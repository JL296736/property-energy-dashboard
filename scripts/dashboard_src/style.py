# -*- coding: utf-8 -*-
"""设计令牌与组件样式（拼装进单文件 <style>）"""

CSS = r"""
:root{
  --bg:#071129; --card:#0d1b3d; --card2:#0a1735;
  --line:rgba(0,174,255,.16); --line2:rgba(148,180,255,.14);
  --cyan:#00d4ff; --cyan-b:#38e1ff; --blue:#0091ea;
  --green:#00e676; --red:#ff4d5e; --orange:#ffa940; --yellow:#ffd54f;
  --gray:#8b9bb8; --text:#dcebff; --dim:#7d93bd; --dimmer:#5a6b8c;
  --num:'Bahnschrift','DIN Alternate','Segoe UI',sans-serif;
  --body:'Microsoft YaHei','PingFang SC','Noto Sans SC',sans-serif;
}
*{margin:0;padding:0;box-sizing:border-box;-webkit-font-smoothing:antialiased;}
html,body{width:100%;height:100%;overflow:hidden;}
body{
  position:relative;font-family:var(--body);color:var(--text);user-select:none;
  background-color:var(--bg);
  background-image:
    radial-gradient(1200px 600px at 50% -10%, rgba(0,120,255,.14), transparent 60%),
    radial-gradient(900px 500px at 88% 112%, rgba(0,200,255,.07), transparent 60%),
    radial-gradient(900px 500px at 8% 112%, rgba(0,150,255,.05), transparent 60%),
    linear-gradient(rgba(148,180,255,.035) 1px, transparent 1px),
    linear-gradient(90deg, rgba(148,180,255,.035) 1px, transparent 1px);
  background-size:1200px 600px,900px 500px,900px 500px,40px 40px,40px 40px;
  background-position:50% -10%,88% 112%,8% 112%,0 0,0 0;
  background-repeat:no-repeat,no-repeat,no-repeat,repeat,repeat;
}
#screen{position:fixed;left:0;top:0;width:100vw;height:100vh;display:flex;flex-direction:column;z-index:1;}

/* ================= 顶部 ================= */
.top{flex:none;position:relative;display:flex;flex-direction:column;
  padding:0.46vh 0.52vw 0.46vh 0.52vw;background:linear-gradient(180deg,rgba(10,24,58,.96),rgba(6,14,38,.86));}
.top::before{content:'';position:absolute;left:0;right:0;top:0;height:0.185vh;
  background:linear-gradient(90deg,transparent,rgba(0,212,255,.9),transparent);}
.top::after{content:'';position:absolute;left:0;right:0;bottom:0;height:0.09vh;
  background:linear-gradient(90deg,transparent,rgba(0,212,255,.5) 18%,rgba(0,212,255,.5) 82%,transparent);}
.top-bar1{flex:none;height:4.6vh;display:flex;align-items:center;gap:1.1vh;}
.brand{width:12.6vw;flex:none;display:flex;align-items:center;gap:0.7vw;cursor:pointer;}
.logo{width:1.82vw;height:3.05vh;flex:none;border-radius:8px;position:relative;
  background:linear-gradient(135deg,rgba(0,212,255,.25),rgba(0,102,255,.15));
  border:1px solid rgba(0,212,255,.45);box-shadow:0 0 14px rgba(0,212,255,.35),inset 0 0 10px rgba(0,212,255,.15);
  display:flex;align-items:center;justify-content:center;}
.logo svg{width:1.05vw;height:1.9vh;}
.brand-name{font-size:0.94vw;font-weight:700;letter-spacing:2px;color:#eaf6ff;
  text-shadow:0 0 12px rgba(0,212,255,.6);line-height:1.15;}
.brand-sub{font-size:0.43vw;letter-spacing:1.2px;color:var(--dim);white-space:nowrap;}
.menu{flex:1;display:flex;align-items:center;justify-content:center;gap:0.3vw;}
.menu a{font-size:0.6vw;color:var(--dim);text-decoration:none;cursor:pointer;
  padding:0.56vh 0.85vw;border-radius:5px;white-space:nowrap;position:relative;transition:.2s;}
.menu a:hover{color:#fff;background:rgba(0,212,255,.08);}
.menu a.on{color:var(--cyan-b);background:rgba(0,212,255,.10);}
.menu a.on::after{content:'';position:absolute;left:10px;right:10px;bottom:1px;height:0.17vh;
  background:linear-gradient(90deg,var(--cyan),transparent);border-radius:2px;}
.top-right{width:16.5vw;flex:none;display:flex;flex-wrap:wrap;align-items:center;justify-content:flex-end;gap:0.2vh 0.36vw;}
.clock{font-size:1vw;font-family:var(--num);font-weight:600;letter-spacing:1px;color:#eaf6ff;
  text-shadow:0 0 12px rgba(0,212,255,.5);line-height:1;font-variant-numeric:tabular-nums;}
.date{font-size:0.50vw;color:var(--dim);letter-spacing:1px;}
.weather{display:flex;align-items:center;gap:0.24vh;flex-wrap:wrap;justify-content:flex-end;}
.wchip{font-size:0.46vw;color:#bcd3f5;background:rgba(0,212,255,.07);border:1px solid rgba(0,212,255,.18);
  border-radius:10px;padding:0.16vh 0.3vw;white-space:nowrap;}
.wchip b{color:#fff;font-weight:600;}

/* 二级标签条 */
.cat-tabs{flex:none;display:flex;align-items:center;gap:0.36vw;padding:0 0.4vw;height:3.05vh;min-height:22px;
  background:linear-gradient(180deg,rgba(8,18,48,.92),rgba(6,14,38,.8));
  border-bottom:1px solid rgba(0,212,255,.16);z-index:2;}
.cat-tab{font-size:0.56vw;color:#9db4dd;padding:0.35vh 0.72vw;border-radius:4px;cursor:pointer;
  white-space:nowrap;letter-spacing:.4px;border:1px solid transparent;transition:.15s;background:transparent;font-family:var(--body);}
.cat-tab:hover{color:#fff;border-color:rgba(0,212,255,.5);}
.cat-tab.on{color:var(--cyan-b);background:rgba(0,212,255,.13);border-color:var(--cyan);box-shadow:0 0 10px rgba(0,212,255,.2);}
.cat-crumb{margin-left:auto;font-size:0.50vw;color:var(--dimmer);letter-spacing:.6px;white-space:nowrap;
  display:flex;align-items:center;gap:0.28vw;}
.cat-crumb b{color:var(--cyan);font-weight:600;}

/* 指标卡 */
.top-bar2{flex:1;display:flex;align-items:stretch;gap:0.5vw;padding:0.3vh 0.1vw 0.1vh 0.1vw;min-height:0;}
.stat{flex:1;min-width:0;position:relative;border-radius:6px;padding:0.42vh 0.55vw;
  display:flex;flex-direction:column;justify-content:center;gap:0.04vh;
  background:linear-gradient(180deg,rgba(16,38,86,.9),rgba(8,19,50,.9));
  border:1px solid var(--line);overflow:hidden;}
.stat::before{content:'';position:absolute;left:0;top:0;bottom:0;width:0.13vw;background:var(--ac,#00d4ff);opacity:.9;}
.stat .t{font-size:0.52vw;color:var(--dim);letter-spacing:.6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.stat .v{font-size:0.96vw;font-family:var(--num);font-weight:600;color:#eaf6ff;line-height:1.06;
  font-variant-numeric:tabular-nums;text-shadow:0 0 10px rgba(0,212,255,.25);white-space:nowrap;}
.stat .v small{font-size:0.46vw;font-family:var(--body);color:var(--dim);font-weight:400;margin-left:0.16vw;}
.stat .d{font-size:0.46vw;color:var(--dim);letter-spacing:.2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.stat .d b{font-weight:600;} .stat .d.up{color:var(--green);} .stat .d.down{color:var(--red);}
.stat .d.warn{color:var(--orange);}

/* ================= 中部 ================= */
.middle{flex:1;display:flex;gap:0.52vw;padding:0.7vh 0.52vw 0.5vh 0.52vw;min-height:0;}
.col-left{width:23.5%;flex:none;display:flex;flex-direction:column;gap:0.7vh;min-height:0;}
.col-center{flex:1;display:flex;flex-direction:column;gap:0.7vh;min-width:0;min-height:0;}
.col-right{width:27.5%;flex:none;display:flex;flex-direction:column;gap:0.7vh;min-height:0;}

.panel{position:relative;display:flex;flex-direction:column;min-height:0;
  background:linear-gradient(180deg,rgba(16,38,86,.82),rgba(8,19,50,.88));
  border:1px solid var(--line);border-radius:8px;box-shadow:0 0 20px rgba(0,120,255,.05);}
.panel::before{content:'';position:absolute;left:-1px;top:-1px;width:0.72vw;height:1.3vh;
  border-left:2px solid rgba(0,212,255,.85);border-top:2px solid rgba(0,212,255,.85);
  border-radius:3px 0 0 0;pointer-events:none;}
.panel::after{content:'';position:absolute;right:-1px;bottom:-1px;width:0.72vw;height:1.3vh;
  border-right:2px solid rgba(0,212,255,.5);border-bottom:2px solid rgba(0,212,255,.5);
  border-radius:0 0 3px 0;pointer-events:none;}
.panel.hero{border-color:rgba(0,212,255,.3);box-shadow:0 0 26px rgba(0,160,255,.14);}
.panel.alert{border-color:rgba(255,77,94,.45);box-shadow:0 0 26px rgba(255,60,80,.16);}
.p-head{flex:none;display:flex;align-items:center;gap:0.5vw;padding:0.62vh 0.62vw 0.5vh 0.62vw;position:relative;}
.p-head::after{content:'';position:absolute;left:12px;right:12px;bottom:0;height:0.08vh;
  background:linear-gradient(90deg,rgba(0,212,255,.35),rgba(0,212,255,.02) 70%,transparent);}
.p-title{font-size:0.7vw;font-weight:600;color:#e4efff;letter-spacing:.8px;
  display:flex;align-items:center;gap:0.45vw;white-space:nowrap;}
.p-title::before{content:'';width:0.16vw;height:1.2vh;border-radius:2px;
  background:linear-gradient(180deg,var(--cyan),#0066ff);box-shadow:0 0 8px rgba(0,212,255,.8);}
.p-extra{margin-left:auto;display:flex;align-items:center;gap:0.4vw;min-width:0;}
.p-body{flex:1;position:relative;padding:0.55vh 0.62vw 0.6vh 0.62vw;min-height:0;display:flex;flex-direction:column;}
.chart-wrap{flex:1;min-height:0;position:relative;}
.chart-wrap svg{position:absolute;left:0;top:0;right:0;bottom:0;width:100%;height:100%;}
.tag{display:inline-block;font-size:0.5vw;padding:0.22vh 0.42vw;border-radius:9px;cursor:pointer;
  border:1px solid rgba(148,180,255,.28);color:var(--dim);white-space:nowrap;transition:.2s;}
.tag:hover{color:#fff;border-color:rgba(0,212,255,.6);}
.tag.on{color:var(--cyan-b);background:rgba(0,212,255,.14);border-color:var(--cyan);}
.tag.red{color:#ff8a93;border-color:rgba(255,77,94,.4);background:rgba(255,77,94,.1);}
.legend-chips{display:flex;gap:0.7vw;font-size:0.5vw;color:var(--dim);white-space:nowrap;}
.legend-chips i{display:inline-block;width:0.36vw;height:0.7vh;border-radius:2px;margin-right:0.16vw;vertical-align:-1px;}

/* 排名 / 进度 */
.rank-list{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;gap:0.3vh;min-height:0;}
.rank-row{display:flex;align-items:center;gap:0.45vw;font-size:0.54vw;height:2vh;flex:none;}
.rank-idx{width:0.95vw;flex:none;text-align:center;font-family:var(--num);color:var(--dim);font-size:0.5vw;}
.rank-idx.topn{color:var(--cyan);text-shadow:0 0 5px rgba(0,212,255,.65);font-weight:700;}
.rank-name{width:4.2vw;flex:none;color:#cfe3ff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.rank-bar{flex:1;min-width:0;height:0.8vh;border-radius:3px;background:rgba(148,180,255,.09);overflow:hidden;}
.rank-fill{display:block;height:100%;border-radius:3px;}
.rank-val{width:3vw;flex:none;text-align:right;font-family:var(--num);color:#eaf6ff;font-size:0.52vw;font-variant-numeric:tabular-nums;}

.online-list{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;gap:0.2vh;}
.online-row{display:flex;align-items:center;gap:0.45vw;font-size:0.54vw;height:1.55vh;flex:none;}
.online-name{width:4vw;flex:none;color:#cfe3ff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.online-bar{flex:1;height:0.72vh;border-radius:4px;background:rgba(148,180,255,.09);overflow:hidden;}
.online-fill{display:block;height:100%;border-radius:4px;min-width:2px;}
.online-val{width:2.4vw;flex:none;text-align:right;font-family:var(--num);font-size:0.52vw;color:#eaf6ff;font-variant-numeric:tabular-nums;}

/* 环形占比 */
.share-body{display:flex;flex-direction:row;gap:0.4vw;align-items:center;flex:1;min-height:0;}
.share-donut{width:44%;flex:none;height:100%;position:relative;}
.share-donut svg{position:absolute;left:0;top:0;width:100%;height:100%;}
.share-legend{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:center;overflow:hidden;}
.sl-row{display:flex;align-items:center;gap:0.3vw;font-size:0.54vw;height:2vh;line-height:1;flex:none;}
.sl-dot{width:0.34vw;height:0.66vh;border-radius:2px;flex:none;}
.sl-name{flex:1;min-width:0;color:#cfe3ff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.sl-val{margin-left:0.3vw;color:#eaf6ff;font-family:var(--num);font-size:0.55vw;white-space:nowrap;}

/* ================= 表格 ================= */
.tbl{flex:1;min-height:0;overflow:hidden;display:flex;flex-direction:column;}
.tbl-hd,.tbl-row{display:flex;align-items:center;font-size:0.52vw;gap:0.2vw;}
.tbl-hd{flex:none;height:2.6vh;color:#8fa8cf;border-bottom:1px solid rgba(148,180,255,.2);
  background:rgba(0,60,140,.18);padding:0 0.3vw;letter-spacing:.4px;}
.tbl-body{flex:1;min-height:0;overflow:hidden;display:flex;flex-direction:column;}
.tbl-row{height:3.1vh;flex:none;border-bottom:1px solid rgba(148,180,255,.08);padding:0 0.3vw;
  transition:.15s;}
.tbl-row:hover{background:rgba(0,140,255,.09);}
.tbl-row.blink{animation:rowflash 1.1s ease-in-out 3;}
@keyframes rowflash{0%,100%{background:transparent;}50%{background:rgba(255,77,94,.22);}}
.cell{overflow:hidden;white-space:nowrap;text-overflow:ellipsis;}
.lv{display:inline-block;font-size:0.46vw;padding:0.1vh 0.3vw;border-radius:3px;line-height:1.5;}
.lv-1{color:#ff8a93;background:rgba(255,77,94,.16);border:1px solid rgba(255,77,94,.45);}
.lv-2{color:#ffc069;background:rgba(255,169,64,.14);border:1px solid rgba(255,169,64,.4);}
.lv-3{color:#8fd6ff;background:rgba(0,212,255,.12);border:1px solid rgba(0,212,255,.35);}
.st-dot{display:inline-block;width:0.36vw;height:0.36vw;border-radius:50%;margin-right:0.2vw;vertical-align:-1px;}
.act{color:var(--cyan);cursor:pointer;font-size:0.5vw;}
.act:hover{text-shadow:0 0 8px rgba(0,212,255,.8);}

/* ================= 底部 ================= */
.bottom{flex:none;height:10.4vh;position:relative;padding:0.5vh 0.52vw 0.7vh 0.52vw;
  background:linear-gradient(0deg,rgba(10,24,58,.96),rgba(6,14,38,.88));display:flex;flex-direction:column;}
.bottom::before{content:'';position:absolute;left:0;right:0;top:0;height:0.08vh;
  background:linear-gradient(90deg,transparent,rgba(0,212,255,.5),transparent);}
.bottom-hint{flex:none;text-align:center;font-size:0.46vw;color:var(--dimmer);letter-spacing:1.4px;
  margin-bottom:0.3vh;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.bottom-hint b{color:rgba(0,212,255,.8);font-weight:500;}
.bottom-nav{flex:1;display:grid;gap:0.4vw;min-height:0;}
.nav-item{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0.15vh;
  border-radius:7px;cursor:pointer;transition:.2s;overflow:hidden;
  background:linear-gradient(180deg,rgba(16,38,86,.8),rgba(8,19,50,.85));
  border:1px solid rgba(148,180,255,.12);}
.nav-item:hover{border-color:rgba(0,212,255,.55);background:linear-gradient(180deg,rgba(20,48,107,.9),rgba(9,23,53,.9));}
.nav-item.active{border-color:var(--cyan);background:linear-gradient(180deg,rgba(0,60,120,.85),rgba(6,26,60,.9));
  box-shadow:0 0 16px rgba(0,180,255,.32),inset 0 0 14px rgba(0,150,255,.16);}
.nav-item.active::before{content:'';position:absolute;left:12%;right:12%;top:0;height:0.14vh;
  background:linear-gradient(90deg,transparent,var(--cyan),transparent);}
.nav-ico{width:0.95vw;height:1.7vh;display:flex;align-items:center;justify-content:center;}
.nav-ico svg{width:100%;height:100%;}
.nav-item.active .nav-ico{color:var(--cyan);filter:drop-shadow(0 0 6px rgba(0,212,255,.6));}
.nav-name{font-size:0.53vw;color:#cfe3ff;white-space:nowrap;letter-spacing:.3px;}
.nav-item.active .nav-name{color:#eaf6ff;font-weight:600;}
.nav-count{font-size:0.42vw;color:var(--dimmer);font-family:var(--num);white-space:nowrap;}
.nav-item.alerting .nav-count{color:#ff8a93;}
.nav-badge{position:absolute;right:0.24vw;top:0.3vh;min-width:0.9vw;height:1.5vh;border-radius:8px;
  background:rgba(255,77,94,.9);color:#fff;font-size:0.4vw;font-family:var(--num);
  display:flex;align-items:center;justify-content:center;padding:0 0.16vw;
  box-shadow:0 0 10px rgba(255,60,80,.6);}

/* ================= 演示控制台 ================= */
.demo-fab{position:fixed;right:1vw;bottom:12vh;width:2.5vw;height:2.5vw;border-radius:50%;z-index:1200;
  background:linear-gradient(135deg,rgba(0,212,255,.9),rgba(0,102,255,.85));border:1px solid rgba(120,220,255,.8);
  box-shadow:0 0 22px rgba(0,180,255,.55);display:flex;align-items:center;justify-content:center;
  cursor:pointer;font-size:0.85vw;color:#05121f;font-weight:700;transition:.2s;}
.demo-fab:hover{transform:scale(1.06);}
.demo-panel{position:fixed;right:1vw;bottom:15.2vh;width:18.5vw;max-height:64vh;z-index:1200;
  display:none;flex-direction:column;border-radius:8px;overflow:hidden;
  background:linear-gradient(180deg,rgba(13,27,61,.98),rgba(6,14,34,.98));
  border:1px solid rgba(0,212,255,.45);box-shadow:0 16px 40px rgba(0,0,0,.6),0 0 26px rgba(0,180,255,.22);}
.demo-panel.show{display:flex;}
.demo-hd{flex:none;display:flex;align-items:center;padding:0.7vh 0.6vw;border-bottom:1px solid rgba(0,212,255,.25);}
.demo-hd .t{font-size:0.6vw;color:#eaf6ff;font-weight:600;letter-spacing:.6px;}
.demo-hd .x{margin-left:auto;cursor:pointer;color:var(--dim);font-size:0.7vw;}
.demo-hd .x:hover{color:#fff;}
.demo-tip{flex:none;font-size:0.44vw;color:var(--dimmer);padding:0.4vh 0.6vw;line-height:1.5;}
.demo-list{flex:1;overflow:auto;padding:0 0.5vw 0.5vh 0.5vw;}
.demo-item{display:flex;align-items:center;gap:0.3vw;padding:0.5vh 0.4vw;margin-top:0.3vh;border-radius:5px;
  background:rgba(16,38,86,.7);border:1px solid rgba(148,180,255,.16);cursor:pointer;transition:.15s;}
.demo-item:hover{border-color:rgba(0,212,255,.6);background:rgba(0,60,120,.5);}
.demo-item .ic{width:0.8vw;flex:none;text-align:center;font-size:0.5vw;color:var(--cyan);}
.demo-item .nm{font-size:0.5vw;color:#cfe3ff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.demo-item .tm{margin-left:auto;font-size:0.42vw;color:var(--dimmer);font-family:var(--num);flex:none;}
.demo-ft{flex:none;display:flex;gap:0.3vw;padding:0.5vh 0.6vw;border-top:1px solid rgba(0,212,255,.2);}
.demo-btn{flex:1;text-align:center;font-size:0.46vw;padding:0.45vh 0;border-radius:4px;cursor:pointer;
  border:1px solid rgba(148,180,255,.3);color:#cfe3ff;background:rgba(8,18,48,.9);}
.demo-btn:hover{border-color:var(--cyan);color:#fff;}
.demo-btn.go{background:rgba(0,212,255,.16);border-color:var(--cyan);color:var(--cyan-b);}

/* ================= 弹窗 / 抽屉 ================= */
.overlay{position:fixed;left:0;top:0;width:100vw;height:100vh;z-index:1400;background:rgba(2,8,26,.68);
  display:none;align-items:center;justify-content:center;backdrop-filter:blur(2px);}
.overlay.show{display:flex;}
.modal{width:34vw;max-height:80vh;display:flex;flex-direction:column;border-radius:8px;
  background:linear-gradient(180deg,#0d1b3d,#08132e);border:1px solid rgba(0,212,255,.4);
  box-shadow:0 0 40px rgba(0,160,255,.25);}
.modal-hd{flex:none;display:flex;align-items:center;padding:0.9vh 1vw;border-bottom:1px solid rgba(0,212,255,.25);}
.modal-hd .t{font-size:0.66vw;color:#eaf6ff;font-weight:600;letter-spacing:.6px;}
.modal-hd .x{margin-left:auto;cursor:pointer;color:var(--dim);font-size:0.7vw;}
.modal-hd .x:hover{color:#fff;}
.modal-bd{flex:1;overflow:auto;padding:0.9vh 1vw;display:flex;flex-direction:column;gap:0.5vh;}
.modal-ft{flex:none;display:flex;justify-content:flex-end;gap:0.4vw;padding:0.7vh 1vw;border-top:1px solid rgba(0,212,255,.2);}
.mbtn{font-size:0.52vw;padding:0.5vh 0.85vw;border-radius:4px;cursor:pointer;border:1px solid transparent;}
.mbtn.go{color:#04121a;background:#00d4ff;font-weight:700;}
.mbtn.no{color:#cfe3ff;background:rgba(8,18,48,.9);border-color:rgba(148,180,255,.3);}
.kv{display:flex;gap:0.5vw;font-size:0.52vw;padding:0.3vh 0;border-bottom:1px dashed rgba(148,180,255,.12);}
.kv .k{width:5vw;flex:none;color:var(--dim);}
.kv .v{flex:1;color:#eaf6ff;}

/* ================= 提示条 ================= */
.toast{position:fixed;left:50%;transform:translateX(-50%);top:8vh;z-index:1600;
  padding:0.7vh 1.1vw;border-radius:6px;font-size:0.52vw;color:#eaf6ff;display:none;
  background:rgba(10,24,58,.96);border:1px solid rgba(0,212,255,.5);box-shadow:0 0 22px rgba(0,180,255,.3);}
.toast.show{display:block;animation:toastin .25s ease-out;}
@keyframes toastin{from{opacity:0;transform:translate(-50%,-6px);}to{opacity:1;transform:translate(-50%,0);}}

/* ================= 通用辅助 ================= */
.flex1{flex:1;min-height:0;}
.row{display:flex;gap:0.4vw;align-items:stretch;}
.pill{display:inline-flex;align-items:center;gap:0.2vw;font-size:0.48vw;color:#bcd3f5;
  background:rgba(0,212,255,.08);border:1px solid rgba(0,212,255,.2);border-radius:10px;padding:0.2vh 0.4vw;}
.pill.ok{color:#8cffc1;border-color:rgba(0,230,118,.4);background:rgba(0,230,118,.1);}
.pill.warn{color:#ffd59a;border-color:rgba(255,169,64,.4);background:rgba(255,169,64,.1);}
.pill.bad{color:#ff9ba3;border-color:rgba(255,77,94,.45);background:rgba(255,77,94,.12);}
.big-num{font-family:var(--num);color:#fff;font-variant-numeric:tabular-nums;}

/* 联动链条 */
.chain{display:flex;align-items:center;gap:0.24vw;flex:none;padding:0.2vh 0;}
.chain-node{flex:1;min-width:0;position:relative;display:flex;flex-direction:column;align-items:center;gap:0.18vh;
  padding:0.55vh 0.3vw;border-radius:6px;transition:.2s;
  background:linear-gradient(180deg,rgba(16,38,86,.8),rgba(8,19,50,.9));
  border:1px solid rgba(148,180,255,.18);}
.chain-node .no{position:absolute;left:0.22vw;top:0.22vh;font-size:0.4vw;color:var(--dimmer);font-family:var(--num);}
.chain-node .nm{font-size:0.5vw;color:#cfe3ff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%;}
.chain-node .it{font-size:0.62vw;font-family:var(--num);color:var(--dimmer);}
.chain-node.wait{opacity:.62;}
.chain-node.run{border-color:var(--cyan);box-shadow:0 0 16px rgba(0,180,255,.4);}
.chain-node.run .it{color:var(--cyan-b);}
.chain-node.ok{border-color:rgba(0,230,118,.55);background:linear-gradient(180deg,rgba(0,60,40,.6),rgba(6,30,22,.9));}
.chain-node.ok .it{color:var(--green);}
.chain-node.bad{border-color:rgba(255,77,94,.6);background:linear-gradient(180deg,rgba(70,10,22,.7),rgba(30,6,12,.9));}
.chain-node.bad .it{color:var(--red);}
.chain-arrow{width:0.7vw;flex:none;color:rgba(0,212,255,.5);text-align:center;font-size:0.55vw;}

/* 日志 */
.logbox{flex:1;min-height:0;overflow:auto;display:flex;flex-direction:column;gap:0.2vh;font-family:var(--num);}
.logline{display:flex;gap:0.4vw;font-size:0.48vw;color:#bcd3f5;padding:0.16vh 0;border-bottom:1px dashed rgba(148,180,255,.1);}
.logline .t{width:3.2vw;flex:none;color:var(--dimmer);}
.logline .s{width:3vw;flex:none;color:#9db4dd;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.logline .m{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.logline.ok .m{color:#8cffc1;} .logline.bad .m{color:#ff9ba3;} .logline.run .m{color:var(--cyan-b);}

/* 平面图 */
.plan-wrap{flex:1;min-height:0;position:relative;}
.plan-wrap svg{position:absolute;left:0;top:0;width:100%;height:100%;}

/* 视频窗 */
.vgrid{flex:1;min-height:0;display:grid;gap:0.3vw;}
.vbox{position:relative;border-radius:5px;overflow:hidden;background:
  repeating-linear-gradient(45deg,rgba(20,40,80,.55) 0 6px,rgba(12,26,54,.55) 6px 12px);
  border:1px solid rgba(148,180,255,.22);display:flex;align-items:center;justify-content:center;}
.vbox .ln{position:absolute;left:0;right:0;bottom:0;padding:0.2vh 0.3vw;font-size:0.44vw;color:#a9c2e6;
  background:linear-gradient(0deg,rgba(2,8,26,.9),transparent);display:flex;}
.vbox .ln .on{margin-left:auto;color:#8cffc1;}
.vbox.alarm{border-color:rgba(255,77,94,.75);box-shadow:inset 0 0 22px rgba(255,60,80,.3);}
.vbox .xhair{position:absolute;left:18%;top:22%;width:26%;height:44%;border:1px solid #ff4d5e;
  box-shadow:0 0 10px rgba(255,77,94,.6);}
.vbox .xhair::after{content:'周界入侵 0.92';position:absolute;left:0;top:-1.5vh;font-size:0.4vw;color:#ffb3b9;white-space:nowrap;}
.vbox .ph{font-size:0.5vw;color:#5f7499;}

/* 详情列表：设备卡 */
.devcards{flex:1;min-height:0;display:grid;gap:0.34vw;}
.devc{position:relative;display:flex;flex-direction:column;gap:0.18vh;padding:0.5vh 0.45vw;border-radius:6px;
  background:linear-gradient(180deg,rgba(15,30,66,.82),rgba(8,18,48,.9));border:1px solid rgba(148,180,255,.15);
  overflow:hidden;cursor:pointer;transition:.15s;}
.devc:hover{border-color:rgba(0,212,255,.6);box-shadow:0 0 14px rgba(0,160,255,.2);}
.devc .hd{display:flex;align-items:center;gap:0.24vw;font-size:0.5vw;color:#cfe3ff;}
.devc .hd .dot{width:0.34vw;height:0.34vw;border-radius:50%;flex:none;}
.devc .hd .nm{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.devc .hd .st{margin-left:auto;font-size:0.44vw;color:var(--dim);flex:none;}
.devc .vv{font-family:var(--num);font-size:0.82vw;color:#fff;font-weight:600;font-variant-numeric:tabular-nums;}
.devc .vv small{font-size:0.42vw;font-family:var(--body);color:var(--dim);font-weight:400;margin-left:0.14vw;}
.devc .sb{font-size:0.44vw;color:var(--dimmer);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.devc.alarm{border-color:rgba(255,77,94,.65);box-shadow:inset 0 0 18px rgba(255,60,80,.18);}

/* 电梯剖面 */
.lift-wrap{flex:1;min-height:0;position:relative;}
.lift-wrap svg{position:absolute;left:0;top:0;width:100%;height:100%;}

/* 报警脉冲 */
.pulse{animation:pulse 1.6s ease-in-out infinite;}
@keyframes pulse{0%,100%{opacity:.55;transform:scale(1);}50%{opacity:1;}}
td .pulse{display:inline-block;}

/* ===== 动效 ===== */
@keyframes fadeUp{from{opacity:0;transform:translateY(1.1vh)}to{opacity:1;transform:none}}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
@keyframes chartIn{from{opacity:0;transform:translateY(.7vh)}to{opacity:1;transform:none}}
@keyframes blinkSoft{0%,100%{opacity:1}50%{opacity:.35}}
@keyframes ripple{from{transform:scale(0);opacity:.55}to{transform:scale(2.8);opacity:0}}
@keyframes scanY{0%{top:6%}100%{top:88%}}
@keyframes noiseFlick{0%,100%{opacity:.16}50%{opacity:.32}}
@keyframes camSwitch{from{opacity:0;transform:scale(1.05)}to{opacity:1;transform:none}}
@keyframes glowPulse{0%,100%{box-shadow:0 0 0 0 rgba(0,212,255,0)}50%{box-shadow:0 0 0 3px rgba(0,212,255,.10)}}

.panel{animation:fadeUp .46s cubic-bezier(.22,.8,.3,1) both;}
.col-left>.panel:nth-child(1){animation-delay:.03s}
.col-left>.panel:nth-child(2){animation-delay:.10s}
.col-left>.panel:nth-child(3){animation-delay:.17s}
.col-center>.panel:nth-child(1){animation-delay:.06s}
.col-center>.panel:nth-child(2){animation-delay:.14s}
.col-right>.panel:nth-child(1){animation-delay:.09s}
.col-right>.panel:nth-child(2){animation-delay:.16s}
.col-right>.panel:nth-child(3){animation-delay:.23s}
.panel:hover{border-color:rgba(0,212,255,.42);box-shadow:0 0 18px rgba(0,150,255,.14),inset 0 0 26px rgba(0,120,255,.06);}
.chart-wrap svg{animation:chartIn .55s ease both;}
.tbl-body{animation:fadeIn .5s ease both;}
.online-list,.rank-list,.chain{animation:fadeIn .45s ease both;}

.tag,.mbtn,.pill,.devc,.nav-item,.menu a,.cat-tab,.act,.demo-item,.demo-btn,
.stat,.p-title,.vbox,.chain-node{position:relative;}
.tag:active,.mbtn:active,.pill:active,.nav-item:active,.menu a:active,
.cat-tab:active,.act:active,.demo-item:active,.demo-btn:active{transform:scale(.96);filter:brightness(1.18);}
.tag,.mbtn,.cat-tab,.act,.demo-btn{transition:transform .12s ease,box-shadow .16s ease,border-color .16s ease,background .16s;}
.devc,.stat,.vbox{transition:transform .18s ease,box-shadow .2s ease,border-color .2s ease;}
.devc:hover,.stat:hover{transform:translateY(-.18vh);border-color:rgba(0,212,255,.5);}
.nav-item:hover .nav-ico{transform:translateY(-.16vh);}
.nav-ico{transition:transform .18s ease;}

.rp{position:absolute;border-radius:50%;pointer-events:none;
  background:radial-gradient(circle,rgba(0,220,255,.55),rgba(0,160,255,.12) 60%,transparent 72%);
  animation:ripple .52s ease-out forwards;}

.blink{animation:blinkSoft 1.5s ease-in-out infinite;}
.nav-item.alerting .nav-badge{animation:blinkSoft 1.8s ease-in-out infinite;}

/* 摄像头合成画面 */
.camwrap{position:absolute;left:0;top:0;right:0;bottom:0;overflow:hidden;}
.camwrap svg{position:absolute;left:0;top:0;width:100%;height:100%;animation:camSwitch .5s ease both;}
.cam-noise{animation:noiseFlick .9s steps(2,end) infinite;}
.cam-scan{position:absolute;left:0;right:0;height:.12vh;background:linear-gradient(90deg,transparent,rgba(140,255,220,.5),transparent);
  animation:scanY 5.4s linear infinite;pointer-events:none;}
.cam-osd{position:absolute;left:.34vw;top:.3vh;font-size:.44vw;color:#b9d8ff;font-family:Bahnschrift;letter-spacing:1px;
  text-shadow:0 0 4px rgba(0,0,0,.8);}
.cam-osd .rec{color:#ff6b78;}
.cam-ts{position:absolute;right:.34vw;top:.3vh;font-size:.44vw;color:#cfe6ff;font-family:Bahnschrift;
  text-shadow:0 0 4px rgba(0,0,0,.8);}
.cam-desc{position:absolute;left:.34vw;bottom:.32vh;font-size:.44vw;color:#9fc0e8;text-shadow:0 0 4px rgba(0,0,0,.8);}

/* 长按拖动换位 */
.panel.dragging{position:relative;z-index:900;pointer-events:none;opacity:.94;cursor:grabbing;
  box-shadow:0 14px 40px rgba(0,0,0,.6),0 0 22px rgba(0,212,255,.28);
  outline:2px solid rgba(0,212,255,.85);outline-offset:-2px;will-change:transform;}
.panel.drop-target{outline:2px solid rgba(0,230,118,.85);outline-offset:-2px;
  box-shadow:0 0 20px rgba(0,230,118,.28),inset 0 0 24px rgba(0,230,118,.08);}
body.layout-drag,body.layout-drag *{user-select:none;}
.bottom-hint .lk{color:rgba(0,212,255,.75);cursor:pointer;font-weight:400;}
.bottom-hint .lk:hover{color:#00d4ff;text-shadow:0 0 6px rgba(0,212,255,.5);}

/* 响应式兜底 */
@media (prefers-reduced-motion:reduce){
  .panel,.tbl-body,.online-list,.rank-list,.chain,.devcards,.chart-wrap svg,.share-donut svg,.camwrap svg{animation:none!important;}
}
@media (max-width:1400px){ .rank-name{width:4.4vw;} }
"""
