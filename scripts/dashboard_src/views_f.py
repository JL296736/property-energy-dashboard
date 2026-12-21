# -*- coding: utf-8 -*-
"""第二批次 B：空调 2 屏 + 污水 1 屏 + 门禁 2 屏"""

TPL_AC_TERM = r"""
<div class="col-left">
  <div class="panel" style="flex:1.15">
    <div class="p-head"><div class="p-title">分区环境</div>
      <div class="p-extra"><span class="pill warn">2 区偏热</span></div></div>
    <div class="p-body" id="acZoneCards" style="gap:.4vh"></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">舒适度分布</div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnComfort"></div><div id="lgComfort"></div></div></div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.35">
    <div class="p-head"><div class="p-title">楼层温度场</div>
      <div class="p-extra"><span class="pill">设定 24.0℃</span><span class="pill warn">4F 25.1℃</span></div></div>
    <div class="p-body" style="padding-top:.2vh"><div class="plan-wrap" id="thermal"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">末端设备</div>
      <div class="p-extra"><span class="tag" onclick="go('ac')">机房 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="termTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">末端调节</div>
      <div class="p-extra"><span class="pill ok">自动 · 时间表</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>3F 办公区</span><span>24.6℃ · 自动</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>4F 办公区</span><span>25.1℃ · 偏高</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>1F 大堂</span><span>24.2℃ · 自动</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>B1 设备区</span><span>23.8℃ · 自动</span></div>
      <div style="margin-top:auto;display:flex;gap:.4vw">
        <span class="mbtn go" style="flex:1;text-align:center" onclick="toast('4F 设定已下调 1℃（演示，仅记录）')">一键调平</span>
        <span class="mbtn no" style="flex:1;text-align:center" onclick="toast('末端策略已下发（演示）')">下发策略</span>
      </div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">能耗与舒适权衡</div></div>
    <div class="p-body"><div class="chart-wrap" id="chComfort"></div></div>
  </div>
</div>
"""

TPL_AC_POLICY = r"""
<div class="col-left">
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">控制策略</div>
      <div class="p-extra"><span class="pill ok">4 启用 · 1 待确认</span></div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="pill ok" style="justify-content:space-between"><span>时间表启停</span><span>08:00–18:30</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>预约制冷</span><span>提前 30 分钟</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>限温 26℃</span><span>已启用</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>无人自动停机</span><span>30 分钟</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>分户计费联动</span><span>待确认费率</span></div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">节能测算</div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="kv"><span class="k">时间表优化</span><span class="v" style="color:#8cffc1">年省 8.2 万 kWh</span></div>
      <div class="kv"><span class="k">限温 26℃</span><span class="v" style="color:#8cffc1">年省 3.6 万 kWh</span></div>
      <div class="kv"><span class="k">无人停机</span><span class="v" style="color:#8cffc1">年省 1.4 万 kWh</span></div>
      <div class="kv"><span class="k">合计折电费</span><span class="v" style="color:#00e676">约 ￥9.8 万/年</span></div>
      <div style="margin-top:auto"><div class="pill" style="display:block;text-align:center;padding:.45vh">测算为建议值，需实测校准</div></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.25">
    <div class="p-head"><div class="p-title">24 小时策略时段</div>
      <div class="p-extra"><span class="pill">工作日模板</span><span class="tag" onclick="toast('已切换周末模板（演示）')">切换模板</span></div></div>
    <div class="p-body" style="padding-top:.2vh"><div class="plan-wrap" id="gantt"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">策略执行效果</div>
      <div class="p-extra"><span class="pill ok">达成率 96%</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chPolicy"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1.15">
    <div class="p-head"><div class="p-title">分户计费</div>
      <div class="p-extra"><span class="pill">按面积分摊</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="acFeeTbl"></div></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">计费口径</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.9">
      <div>· 冷量分摊：面积 70% + 运行时长 30%</div>
      <div>· 单价 0.62 元/kWh 冷量</div>
      <div>· 空置单元按 50% 收取</div>
      <div>· 本期仅出模拟账单，不进财务</div>
    </div>
  </div>
</div>
"""

TPL_WATER_CTRL = r"""
<div class="col-left">
  <div class="panel" style="flex:1.2">
    <div class="p-head"><div class="p-title">远程控制</div>
      <div class="p-extra"><span class="pill warn">需二次确认</span></div></div>
    <div class="p-body" id="ctrlList" style="gap:.35vh"></div>
  </div>
  <div class="panel" style="flex:.8">
    <div class="p-head"><div class="p-title">控制权限</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.9">
      <div>· 值班岗：仅启停，不可改参数</div>
      <div>· 主管：可改频率与设定值</div>
      <div>· 经理：全部 + 检修挂牌</div>
      <div>· 所有下发留痕，5 分钟可撤回</div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.15">
    <div class="p-head"><div class="p-title">安全联锁</div>
      <div class="p-extra"><span class="pill ok">5 / 5 生效</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="interlockTbl"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">有限空间作业</div>
      <div class="p-extra"><span class="pill">今日 0 项 · 本周 2 项</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="spaceWorkTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">气体与通风</div>
      <div class="p-extra"><span class="pill ok">H₂S 4.2ppm</span></div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="kv"><span class="k">H₂S</span><span class="v">4.2 ppm · 阈值 10</span></div>
      <div class="kv"><span class="k">甲烷</span><span class="v">0.8 %LEL · 阈值 25</span></div>
      <div class="kv"><span class="k">氧气</span><span class="v">20.8 %</span></div>
      <div class="kv"><span class="k">排风机</span><span class="v">1 运 1 备 · 联动</span></div>
      <div style="margin-top:auto"><span class="mbtn no" style="display:block;text-align:center" onclick="toast('强制排风已启动（演示，仅记录）')">强制排风</span></div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">操作日志</div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="ctrlLogTbl"></div></div>
  </div>
</div>
"""

TPL_DOOR_AUTH = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">授权概况</div>
      <div class="p-extra"><span class="pill ok">1,286 人</span></div></div>
    <div class="p-body" id="authStat"></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">访客在园</div>
      <div class="p-extra"><span class="pill">6 人 · 今日 24</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>已签到</span><span>6 人</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>待离园</span><span>4 人 · 超 2h</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>临时权限</span><span>8 条 · 到期 2</span></div>
      <div class="pill" style="justify-content:space-between"><span>黑名单</span><span>3 人</span></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.25">
    <div class="p-head"><div class="p-title">权限矩阵 · 区域 × 角色</div>
      <div class="p-extra"><span class="pill ok">最小权限</span>
      <span class="tag" onclick="toast('权限变更需二次审批（演示）')">申请变更</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="authMatrix"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">访客登记</div>
      <div class="p-extra"><span class="tag" onclick="toast('已生成访客邀约码 FK-2412（演示）')">邀约</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="visitorTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">临时权限</div>
      <div class="p-extra"><span class="pill">8 条</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="tempAuthTbl"></div></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">授权风险</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill warn" style="justify-content:space-between"><span>长期未使用</span><span>32 张卡 · 建议回收</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>权限重叠</span><span>0 条</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>离职未回收</span><span>0 人</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>双人复核</span><span>敏感区已启用</span></div>
    </div>
  </div>
</div>
"""

TPL_DOOR_LOG = r"""
<div class="col-left">
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">开门策略</div>
      <div class="p-extra"><span class="pill ok">5 启用</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>双门互锁</span><span>财务室 · 启用</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>反潜回</span><span>全区域 · 启用</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>胁迫码</span><span>静默报警 + 视频</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>门长时间未关</span><span>30 秒告警</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>尾随检测</span><span>试点 2 处</span></div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">检索条件</div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="kv"><span class="k">时间</span><span class="v">今日 00:00–14:30</span></div>
      <div class="kv"><span class="k">点位</span><span class="v">全部 · 96 个</span></div>
      <div class="kv"><span class="k">结果</span><span class="v">全部 · 异常优先</span></div>
      <div class="kv"><span class="k">检索量</span><span class="v">1,842 条</span></div>
      <div style="margin-top:auto"><span class="mbtn no" style="display:block;text-align:center" onclick="toast('记录已导出 CSV（演示）')">导出记录</span></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.35">
    <div class="p-head"><div class="p-title">通行记录</div>
      <div class="p-extra"><span class="pill">异常 3 条</span><span class="tag" onclick="go('door')">通行总控 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="logTbl"></div></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">分时通行量</div></div>
    <div class="p-body"><div class="chart-wrap" id="chDoorLog"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">异常记录</div>
      <div class="p-extra"><span class="pill bad">3 条</span></div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="pill bad" style="justify-content:space-between"><span>3F 东消防门</span><span>胁迫码 08:36</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>B1 车库门</span><span>未关 18 分钟</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>2F 财务室</span><span>尾随 1 次</span></div>
      <div style="margin-top:auto"><div class="pill" style="display:block;text-align:center;padding:.45vh">异常均需值班岗 5 分钟内确认</div></div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">合规留痕</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.9">
      <div>· 记录保存 ≥ 180 天</div>
      <div>· 导出需审批并加水印</div>
      <div>· 敏感区域记录双备份</div>
      <div>· 本期为演示数据</div>
    </div>
  </div>
</div>
"""


def _init_ac_term():
    return r"""
function initAcTerm() {
  document.getElementById('acZoneCards').innerHTML = AC_ENV.map(function (e, i) {
    const hot = e[4] === 'warn';
    return '<div style="display:flex;align-items:center;gap:.5vw;padding:.45vh .5vw;border-radius:5px;' +
      'background:rgba(16,38,86,.55);border:1px solid ' + (hot ? 'rgba(255,169,64,.45)' : 'rgba(148,180,255,.16)') + '">' +
      '<span style="width:5vw;flex:none;font-size:.52vw;color:#cfe3ff">' + e[0] + '</span>' +
      '<span style="font-family:Bahnschrift;font-size:.8vw;color:' + (hot ? '#ffa940' : '#eaf6ff') + '">' + e[1] + '<small style="font-size:.42vw;color:#7d93bd">℃</small></span>' +
      '<span style="font-size:.44vw;color:#7d93bd">湿 ' + e[2] + '%</span>' +
      '<span style="margin-left:auto;font-size:.44vw;color:#7d93bd">CO₂ ' + e[3] + 'ppm</span></div>';
  }).join('');
  drawDonut('dnComfort', [['舒适', 68, '#00e676'], ['偏热', 22, '#ffa940'],
    ['偏冷', 8, '#00d4ff'], ['偏差', 2, '#ff4d5e']], { center: '96.2', unit: '% 达标' });
  document.getElementById('lgComfort').innerHTML = legendHtml([['舒适', 68, '#00e676'], ['偏热', 22, '#ffa940'],
    ['偏冷', 8, '#00d4ff'], ['偏差', 2, '#ff4d5e']]);
  drawThermal('thermal');
  document.getElementById('termTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:22%">末端</span><span class="cell" style="width:12%">区域</span>' +
    '<span class="cell" style="width:14%">送风</span><span class="cell" style="flex:1">阀位</span>' +
    '<span class="cell" style="width:12%">状态</span></div><div class="tbl-body">' +
    [['AHU-3F-01', '3F', '18.6℃', '62%', '自动'], ['AHU-4F-01', '4F', '19.4℃', '88%', '偏高'],
     ['FCU-3F-12', '3F', '—', '45%', '自动'], ['FCU-4F-08', '4F', '—', '96%', '偏高'],
     ['AHU-1F-01', '1F', '17.8℃', '54%', '自动'], ['FCU-B1-03', 'B1', '—', '38%', '自动']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:22%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:12%;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="width:14%;font-family:Bahnschrift;color:#8fb0d8">' + r[2] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift;color:#9db4dd">' + r[3] + '</span>' +
      '<span class="cell" style="width:12%;color:' + (r[4] === '自动' ? '#8cffc1' : '#ffd59a') + '">' + r[4] + '</span></div>').join('') + '</div>';
  drawLine('chComfort', { labels: ['6','8','10','12','14','16','18'], max: 30, series: [
    { data: [12.4, 18.6, 22.1, 24.4, 23.8, 21.2, 16.4], color: '#00d4ff', fill: true },
    { data: [24.2, 24.4, 24.6, 24.9, 25.1, 24.8, 24.6], color: '#00e676', dash: true, width: 1.3 }
  ]});
}
function drawThermal(id) {
  const b = box(id); if (!b) return;
  const svg = svgEl('svg', { viewBox: '0 0 900 400', preserveAspectRatio: 'xMidYMid meet' }, null);
  const zones = [
    ['3F 办公', 40, 40, 250, 150, '24.6', '#00e676'], ['3F 会议', 310, 40, 180, 150, '24.2', '#00e676'],
    ['3F 茶水', 510, 40, 150, 150, '24.8', '#ffeb3b'], ['3F 走廊', 680, 40, 180, 150, '24.4', '#00e676'],
    ['4F 办公', 40, 210, 250, 150, '25.1', '#ffa940'], ['4F 会议', 310, 210, 180, 150, '24.9', '#ffeb3b'],
    ['4F 茶水', 510, 210, 150, 150, '25.0', '#ffa940'], ['4F 走廊', 680, 210, 180, 150, '24.6', '#00e676']
  ];
  zones.forEach(([n, x, y, w, h, t, col]) => {
    svgEl('rect', { x, y, width: w, height: h, rx: 6, fill: col, opacity: 0.22, stroke: col, 'stroke-width': 1.1 }, svg);
    const tt = svgEl('text', { x: x + 12, y: y + 24, fill: '#dcebff', 'font-size': 13, 'font-weight': 600 }, svg);
    tt.textContent = n;
    const tv = svgEl('text', { x: x + w / 2, y: y + h / 2 + 12, 'text-anchor': 'middle', fill: '#fff', 'font-size': 26, 'font-family': 'Bahnschrift', 'font-weight': 600 }, svg);
    tv.textContent = t + '°';
    const st = svgEl('text', { x: x + w / 2, y: y + h / 2 + 34, 'text-anchor': 'middle', fill: col, 'font-size': 11 }, svg);
    st.textContent = parseFloat(t) > 24.9 ? '偏高 · 建议下调' : '舒适区间';
  });
  const lg = svgEl('text', { x: 450, y: 386, 'text-anchor': 'middle', fill: 'rgba(140,180,230,.55)', 'font-size': 11, 'letter-spacing': 3 }, svg);
  lg.textContent = '绿 = 舒适 24.0–24.9℃　黄 / 橙 = 偏高　温度场为演示插值';
  b.el.innerHTML = '';
  b.el.appendChild(svg);
}
"""


def _init_ac_policy():
    return r"""
function initAcPolicy() {
  drawGantt('gantt');
  drawLine('chPolicy', { labels: ['一','二','三','四','五','六','日'], max: 40, series: [
    { data: [26.4, 25.8, 24.9, 26.1, 22.4, 14.8, 12.6], color: '#00d4ff', bar: true },
    { data: [28.6, 28.2, 27.4, 28.8, 25.1, 18.2, 16.4], color: '#7c4dff', width: 1.5, dash: true }
  ]});
  document.getElementById('acFeeTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:30%">单元</span><span class="cell" style="width:22%">冷量</span>' +
    '<span class="cell" style="flex:1">金额</span></div><div class="tbl-body">' +
    [['3F-301', '12,860 kWh', '￥7,973'], ['3F-302', '10,240 kWh', '￥6,349'],
     ['4F-401', '14,180 kWh', '￥8,792'], ['4F-402', '8,640 kWh', '￥5,357'],
     ['1F 商业', '6,420 kWh', '￥3,980'], ['空置单元', '2,180 kWh', '￥676 · 5 折']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:30%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:22%;font-family:Bahnschrift;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift;color:#8ff0c1">' + r[2] + '</span></div>').join('') + '</div>';
}
function drawGantt(id) {
  const b = box(id); if (!b) return;
  const svg = svgEl('svg', { viewBox: '0 0 900 360', preserveAspectRatio: 'xMidYMid meet' }, null);
  const x0 = 90, w = 780, y0 = 40, rowH = 74;
  for (let h = 0; h <= 24; h += 2) {
    const x = x0 + w * h / 24;
    svgEl('line', { x1: x, y1: y0 - 16, x2: x, y2: y0 + rowH * 3 - 10, stroke: 'rgba(148,180,255,.12)' }, svg);
    const t = svgEl('text', { x, y: y0 - 22, 'text-anchor': 'middle', fill: '#5a6b8c', 'font-size': 10 }, svg);
    t.textContent = h;
  }
  const rows = [
    ['空调', [[8, 12.5, '#00d4ff', '制冷'], [13, 18.5, '#00d4ff', '制冷'], [18.5, 20, '#ffa940', '预约']]],
    ['照明', [[7, 9, '#ffeb3b', '全亮'], [9, 18, '#00e676', '分区'], [18, 22, '#ffeb3b', '公区']]],
    ['充电', [[0, 6, '#00e676', '谷电'], [6, 10, '#7c4dff', '常规'], [22, 24, '#00e676', '谷电']]]
  ];
  rows.forEach((r, ri) => {
    const y = y0 + ri * rowH;
    const nm = svgEl('text', { x: 12, y: y + 30, fill: '#cfe3ff', 'font-size': 13 }, svg);
    nm.textContent = r[0];
    r[1].forEach(([s, e, col, lab]) => {
      const xa = x0 + w * s / 24, xb = x0 + w * e / 24;
      svgEl('rect', { x: xa, y: y + 8, width: Math.max(2, xb - xa), height: 34, rx: 4, fill: col, opacity: .3, stroke: col, 'stroke-width': 1 }, svg);
      const t2 = svgEl('text', { x: (xa + xb) / 2, y: y + 30, 'text-anchor': 'middle', fill: '#eaf6ff', 'font-size': 10 }, svg);
      t2.textContent = lab;
    });
  });
  b.el.innerHTML = '';
  b.el.appendChild(svg);
}
"""


def _init_water_ctrl():
    return r"""
function initWaterCtrl() {
  const ctrls = [['1# 提升泵', '运行', '48.2 Hz'], ['2# 提升泵', '待机', '—'],
    ['1# 曝气风机', '运行', '62%'], ['2# 曝气风机', '待机', '—'],
    ['加药泵', '运行', '4.2 L/h'], ['排风机', '运行', '1 / 2']];
  document.getElementById('ctrlList').innerHTML = ctrls.map(c =>
    '<div style="display:flex;align-items:center;gap:.4vw;font-size:.5vw;padding:.4vh 0;border-bottom:1px dashed rgba(148,180,255,.1)">' +
    '<span style="flex:1;color:#cfe3ff">' + c[0] + '</span>' +
    '<span style="width:3vw;color:' + (c[1] === '运行' ? '#8cffc1' : '#7d93bd') + '">' + c[1] + '</span>' +
    '<span style="width:3.4vw;font-family:Bahnschrift;color:#8fb0d8">' + c[2] + '</span>' +
    '<span class="mbtn no" style="padding:.2vh .5vw;cursor:pointer" onclick="toast(\'' + c[0] + ' 启停指令需二次确认（演示）\')">启停</span></div>').join('');
  document.getElementById('interlockTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:26%">联锁</span><span class="cell" style="flex:1">条件</span>' +
    '<span class="cell" style="width:16%">动作</span></div><div class="tbl-body">' +
    [['H₂S 超限', '> 10 ppm', '声光 + 强制排风'],
     ['有限空间未审批', '门禁未授权', '禁止入场'],
     ['液位超高', '> 4.2 m', '提升泵全开'],
     ['曝气池 DO 过低', '< 1.5 mg/L', '风机提频'],
     ['出水超标', 'COD > 50', '留样 + 上报']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:26%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="width:16%;color:#8ff0c1">' + r[2] + '</span></div>').join('') + '</div>';
  document.getElementById('spaceWorkTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:16%">日期</span><span class="cell" style="width:24%">作业</span>' +
    '<span class="cell" style="flex:1">审批</span><span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['12-16', '调节池清淤', '经理已批 · 2 人监护', '计划'],
     ['12-10', '格栅机检修', '主管已批 · 已完成', '完成'],
     ['12-02', 'MBR 膜更换', '经理已批 · 已完成', '完成']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:16%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:24%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:14%;color:' + (r[3] === '完成' ? '#8cffc1' : '#ffd59a') + '">' + r[3] + '</span></div>').join('') + '</div>';
  document.getElementById('ctrlLogTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:20%">时间</span><span class="cell" style="width:26%">操作</span>' +
    '<span class="cell" style="flex:1">人</span></div><div class="tbl-body">' +
    [['07:58', '曝气风机 62%', '韦*成'], ['07:40', '提升泵启', '系统'], ['06:22', '加药泵 4.2L/h', '韦*成']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:20%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:26%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span></div>').join('') + '</div>';
}
"""


def _init_door_auth():
    return r"""
function initDoorAuth() {
  document.getElementById('authStat').innerHTML =
    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:.4vw">' +
    [['授权人数', '1,286'], ['今日新增', '12'], ['已发卡', '1,240'], ['人脸录入', '986']].map(x =>
      '<div style="padding:.5vh .45vw;border-radius:5px;background:rgba(16,38,86,.6);border:1px solid rgba(148,180,255,.14)">' +
      '<div style="font-size:.44vw;color:#7d93bd">' + x[0] + '</div>' +
      '<div style="font-family:Bahnschrift;font-size:.8vw;color:#eaf6ff">' + x[1] + '</div></div>').join('') + '</div>' +
    '<div style="margin-top:1vh;display:flex;flex-direction:column;gap:.35vh">' +
    '<div class="pill ok" style="justify-content:space-between"><span>内部员工</span><span>268 人</span></div>' +
    '<div class="pill" style="justify-content:space-between"><span>租户员工</span><span>986 人</span></div>' +
    '<div class="pill" style="justify-content:space-between"><span>外包/维保</span><span>32 人</span></div></div>';
  document.getElementById('authMatrix').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:22%">区域</span>' +
    ['员工', '租户', '访客', '外包'].map(r =>
      '<span class="cell" style="width:19%;text-align:center">' + r + '</span>').join('') + '</div>' +
    '<div class="tbl-body">' + [
      ['1F 大堂', ['RW', 'RW', 'R', 'RW']],
      ['3F 办公', ['RW', 'RW', 'N', 'R']],
      ['4F 办公', ['RW', 'RW', 'N', 'R']],
      ['B1 车库', ['RW', 'RW', 'N', 'R']],
      ['B2 设备层', ['RW', 'N', 'N', 'RW']],
      ['财务室', ['RW', 'N', 'N', 'N']]
    ].map(r => '<div class="tbl-row"><span class="cell" style="width:22%;color:#cfe3ff">' + r[0] + '</span>' +
      r[1].map(p => '<span class="cell" style="width:19%;text-align:center;font-family:Bahnschrift;color:' +
        (p === 'RW' ? '#8cffc1' : p === 'R' ? '#8fb0d8' : '#5a6b8c') + '">' + p + '</span>').join('') + '</div>').join('') +
    '</div>';
  document.getElementById('visitorTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:14%">时间</span><span class="cell" style="width:18%">访客</span>' +
    '<span class="cell" style="flex:1">受访</span><span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['08:22', '陈*', '3F-302 李工', '在园'], ['09:10', '黄*明', '4F-401 王经理', '在园'],
     ['09:48', '刘*', '1F 商业', '已离'], ['10:26', '吴*', 'B2 设备层', '在园'],
     ['11:02', '郑*', '3F-301', '超时']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:14%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:18%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:14%;color:' + (r[3] === '超时' ? '#ff8a93' : r[3] === '在园' ? '#8cffc1' : '#7d93bd') + '">' + r[3] + '</span></div>').join('') + '</div>';
  document.getElementById('tempAuthTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:24%">对象</span><span class="cell" style="flex:1">范围</span>' +
    '<span class="cell" style="width:22%">到期</span></div><div class="tbl-body">' +
    [['访客-陈*', '3F 办公', '今日 18:00'], ['外包-张', 'B2 设备层', '今日 17:00'],
     ['维保-李', '全部电梯厅', '12-16'], ['访客-吴*', 'B1 车库', '今日 16:30']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:24%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="width:22%;color:#ffd59a">' + r[2] + '</span></div>').join('') + '</div>';
}
"""


def _init_door_log():
    return r"""
function initDoorLog() {
  document.getElementById('logTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:10%">时间</span><span class="cell" style="width:20%">点位</span>' +
    '<span class="cell" style="width:12%">方式</span><span class="cell" style="width:18%">人员</span>' +
    '<span class="cell" style="flex:1">结果</span></div><div class="tbl-body">' +
    [['08:41', '3F 东消防门', '胁迫码', '未登记', '静默报警 · 已推送'],
     ['08:36', '1F 大堂闸机', '人脸', '*琳', '放行'],
     ['08:30', 'B1 车库门', '刷卡', '*强', '放行 · 门未关 18 分'],
     ['08:22', '2F 财务室', '人脸', '王*', '放行 · 尾随 1 人'],
     ['08:15', '4F 电梯厅', '二维码', '访客-陈*', '放行'],
     ['08:02', '1F 大堂闸机', '人脸', '*明', '放行']].map(r =>
      '<div class="tbl-row"' + (r[4].indexOf('报警') >= 0 ? ' style="background:rgba(255,77,94,.08)"' : '') + '>' +
      '<span class="cell" style="width:10%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:20%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="width:12%;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:18%;color:#9db4dd">' + r[3] + '</span>' +
      '<span class="cell" style="flex:1;color:' + (r[4].indexOf('报警') >= 0 || r[4].indexOf('尾随') >= 0 ? '#ff8a93' : '#8cffc1') + '">' + r[4] + '</span></div>').join('') + '</div>';
  drawLine('chDoorLog', { labels: ['0','4','8','12','16','20','24'], max: 400, series: [
    { data: [12, 8, 168, 96, 84, 46, 22], color: '#00d4ff', bar: true }
  ]});
}
"""


VIEW_AC_TERM = {
    'key': 'ac-terminal', 'module': 'ac', 'title': '末端与舒适度', 'group': '设施',
    'kpis': [
        {'t': '末端设备', 'v': '98', 'u': '台', 'd': 'AHU 12 · FCU 86', 'ac': '#00d4ff'},
        {'t': '温度达标', 'v': '96.2', 'u': '%', 'd': '2 区偏高', 'ac': '#ffa940'},
        {'t': '平均温度', 'v': '24.6', 'u': '℃', 'd': '设定 24.0℃', 'ac': '#00e676'},
        {'t': '平均 CO₂', 'v': '620', 'u': 'ppm', 'd': '限值 1000', 'ac': '#00e676'},
    ],
    'body': TPL_AC_TERM, 'init': 'initAcTerm',
}

VIEW_AC_POLICY = {
    'key': 'ac-policy', 'module': 'ac', 'title': '策略与计费', 'group': '设施',
    'kpis': [
        {'t': '生效策略', 'v': '4', 'u': '条', 'd': '1 条待确认', 'ac': '#00d4ff'},
        {'t': '策略达成', 'v': '96', 'u': '%', 'd': '偏差 2 次', 'ac': '#00e676'},
        {'t': '预计年省', 'v': '13.2', 'u': '万kWh', 'd': '折 ￥9.8 万', 'ac': '#00e676'},
        {'t': '分户计费', 'v': '6', 'u': '户', 'd': '模拟账单', 'ac': '#00d4ff'},
    ],
    'body': TPL_AC_POLICY, 'init': 'initAcPolicy',
}

VIEW_WATER_CTRL = {
    'key': 'water-ctrl', 'module': 'water', 'title': '控制与安全', 'group': '设施',
    'kpis': [
        {'t': '可控设备', 'v': '22', 'u': '台', 'd': '6 类 · 全部远程', 'ac': '#00d4ff'},
        {'t': '安全联锁', 'v': '5/5', 'u': '', 'd': '全部生效', 'ac': '#00e676'},
        {'t': '有限空间', 'v': '0', 'u': '项', 'd': '今日无作业', 'ac': '#00d4ff'},
        {'t': 'H₂S', 'v': '4.2', 'u': 'ppm', 'd': '阈值 10 · 正常', 'ac': '#ffa940'},
    ],
    'body': TPL_WATER_CTRL, 'init': 'initWaterCtrl',
}

VIEW_DOOR_AUTH = {
    'key': 'door-auth', 'module': 'door', 'title': '权限与访客', 'group': '安全',
    'kpis': [
        {'t': '授权人数', 'v': '1,286', 'u': '人', 'd': '今日新增 12', 'ac': '#00d4ff'},
        {'t': '在园访客', 'v': '6', 'u': '人', 'd': '今日到访 24', 'ac': '#ffa940'},
        {'t': '临时权限', 'v': '8', 'u': '条', 'd': '今日到期 2', 'ac': '#00d4ff'},
        {'t': '待回收卡', 'v': '32', 'u': '张', 'd': '长期未使用', 'ac': '#ffa940'},
    ],
    'body': TPL_DOOR_AUTH, 'init': 'initDoorAuth',
}

VIEW_DOOR_LOG = {
    'key': 'door-log', 'module': 'door', 'title': '策略与记录', 'group': '安全',
    'kpis': [
        {'t': '今日通行', 'v': '1,842', 'u': '人次', 'd': '高峰 08:30', 'ac': '#00d4ff'},
        {'t': '异常', 'v': '3', 'u': '条', 'd': '胁迫 1 · 尾随 1', 'ac': '#ff4d5e'},
        {'t': '策略生效', 'v': '5', 'u': '条', 'd': '双门互锁等', 'ac': '#00e676'},
        {'t': '留痕保存', 'v': '180', 'u': '天', 'd': '导出需审批', 'ac': '#00d4ff'},
    ],
    'body': TPL_DOOR_LOG, 'init': 'initDoorLog',
}
