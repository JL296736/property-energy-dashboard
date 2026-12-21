# -*- coding: utf-8 -*-
"""平台三屏 + 其余子页占位"""

TPL_WORK = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">工单概览</div>
      <div class="p-extra"><span class="pill warn">3 待处理</span></div></div>
    <div class="p-body" id="workStat"></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">处理时效</div></div>
    <div class="p-body"><div class="chart-wrap" id="chWork"></div></div>
  </div>
</div>
<div class="col-center">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">工单池</div>
      <div class="p-extra"><span class="tag" onclick="toast('已按 SLA 超时排序（演示）')">按超时排序</span>
      <span class="tag" onclick="toast('工单已导出（演示）')">导出</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="workTbl"></div></div>
  </div>
</div>
<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">巡检计划</div>
      <div class="p-extra"><span class="pill">本月 20 项</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">已完成</span><span class="v" style="color:#8cffc1">18 项</span></div>
      <div class="kv"><span class="k">待执行</span><span class="v">2 项 · 今日 1 项</span></div>
      <div class="kv"><span class="k">漏检</span><span class="v" style="color:#ff8a93">0 项</span></div>
      <div class="kv"><span class="k">扫码巡检</span><span class="v">留入口 · 本期不做</span></div>
      <div style="margin-top:auto;display:flex;flex-direction:column;gap:.3vh">
        <div class="pill ok" style="justify-content:space-between"><span>消防设施月检</span><span>08:20 完成</span></div>
        <div class="pill warn" style="justify-content:space-between"><span>污水站日巡</span><span>待执行 14:00</span></div>
        <div class="pill warn" style="justify-content:space-between"><span>电梯半月保</span><span>待执行 · 明日</span></div>
      </div>
    </div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">责任分布</div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnWork"></div><div id="lgWork"></div></div></div>
  </div>
</div>
"""

TPL_PLAT_REPORT = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">报表模板</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill" style="justify-content:space-between"><span>能源日报</span><span>每日 08:00</span></div>
      <div class="pill" style="justify-content:space-between"><span>能耗月报</span><span>次月 3 日</span></div>
      <div class="pill" style="justify-content:space-between"><span>安全事件月报</span><span>次月 5 日</span></div>
      <div class="pill" style="justify-content:space-between"><span>水质上报</span><span>每 2 小时</span></div>
      <div class="pill" style="justify-content:space-between"><span>碳排台账</span><span>每月</span></div>
      <div class="pill" style="justify-content:space-between"><span>设备完好率</span><span>每季度</span></div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">订阅与推送</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">订阅人</span><span class="v">12 人</span></div>
      <div class="kv"><span class="k">推送渠道</span><span class="v">邮件 · 站内消息</span></div>
      <div class="kv"><span class="k">本月成功</span><span class="v" style="color:#8cffc1">38 / 38</span></div>
      <div class="kv"><span class="k">失败重试</span><span class="v">0</span></div>
    </div>
  </div>
</div>
<div class="col-center">
  <div class="panel" style="flex:1.15">
    <div class="p-head"><div class="p-title">报表生成与下发</div>
      <div class="p-extra"><span class="tag" onclick="toast('已生成演示报表（PDF/Excel 双格式）')">立即生成</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="repTbl"></div></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">近 7 日下发量</div></div>
    <div class="p-body"><div class="chart-wrap" id="chRep"></div></div>
  </div>
</div>
<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">对外上报</div>
      <div class="p-extra"><span class="pill ok">全部成功</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">省环保平台</span><span class="v">HJ 212 · 24 条</span></div>
      <div class="kv"><span class="k">城市消防平台</span><span class="v">GB/T 26875 · 12 条</span></div>
      <div class="kv"><span class="k">住建能耗平台</span><span class="v">每日 1 条</span></div>
      <div class="kv"><span class="k">集团报表</span><span class="v">周报 · 待发</span></div>
      <div style="margin-top:auto"><div class="pill warn" style="text-align:center;padding:.5vh">本期以导出与邮件推送模拟，不真实对接监管平台</div></div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">口径说明</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.9">
      <div>· 能耗口径为分项计量表读数，日切 00:00</div>
      <div>· 折标煤系数 0.1229 tce/万kWh</div>
      <div>· 碳排因子 0.5703 tCO₂/MWh（南方区域）</div>
      <div>· 金额为模拟账单，不进财务系统</div>
    </div>
  </div>
</div>
"""

TPL_PLAT_ROLE = r"""
<div class="col-left" style="width:20%">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">角色</div>
      <div class="p-extra"><span class="pill">4 类</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill" style="justify-content:space-between"><span>物业经理</span><span>1 人</span></div>
      <div class="pill" style="justify-content:space-between"><span>能源主管</span><span>2 人</span></div>
      <div class="pill" style="justify-content:space-between"><span>值班岗</span><span>6 人</span></div>
      <div class="pill" style="justify-content:space-between"><span>维保/外包</span><span>18 人</span></div>
      <div class="pill" style="justify-content:space-between"><span>业主（二期）</span><span>—</span></div>
    </div>
  </div>
  <div class="panel" style="flex:.8">
    <div class="p-head"><div class="p-title">数据权限</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.9">
      <div>· 值班岗：只看本班数据</div>
      <div>· 主管：全模块只读 + 工单</div>
      <div>· 经理：全部 + 导出</div>
      <div>· 外包：仅本人工单</div>
    </div>
  </div>
</div>
<div class="col-center">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">权限矩阵 · 模块 × 角色</div>
      <div class="p-extra"><span class="pill ok">最小权限原则</span>
      <span class="tag" onclick="toast('权限变更需二次审批（演示）')">申请变更</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="roleTbl"></div></div>
  </div>
</div>
<div class="col-right" style="width:24%">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">操作审计</div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="auditTbl"></div></div>
  </div>
</div>
"""

TPL_HOLD = r"""
<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1.6vh">
  <div style="width:46vw;padding:3vh 2vw;border-radius:10px;background:rgba(13,27,61,.7);
    border:1px solid rgba(148,180,255,.18);text-align:center">
    <div style="font-size:.62vw;letter-spacing:6px;color:#5f7499">SECOND BATCH</div>
    <div style="font-size:1.5vw;color:#eaf6ff;font-family:Bahnschrift;margin:.8vh 0">__TITLE__</div>
    <div style="font-size:.56vw;color:#8fb0d8;line-height:2">
      本屏已纳入 P0-2 / P1 批次，结构与需求序号已在设计方案锁定，<br/>当前批次先跑通主线动线，此屏留白不占位。
    </div>
    <div style="display:flex;gap:.6vw;justify-content:center;margin-top:2vh">
      __TAGS__
    </div>
    <div style="margin-top:2.4vh">
      <span class="mbtn go" style="display:inline-block;padding:.6vh 1.6vw;cursor:pointer"
        onclick="go('index')">返回总控首页</span>
    </div>
  </div>
  <div style="font-size:.46vw;color:#4a5f85">模块：__MODULE__ · 演示数据，不接真实设备</div>
</div>
"""


def _init_work():
    return r"""
function initWork() {
  document.getElementById('workStat').innerHTML =
    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:.4vw">' +
    [['待处理', '3'], ['处理中', '5'], ['今日完成', '11'], ['SLA 达成', '94%']].map(x =>
      '<div style="padding:.55vh .5vw;border-radius:5px;background:rgba(16,38,86,.6);border:1px solid rgba(148,180,255,.14)">' +
      '<div style="font-size:.46vw;color:#7d93bd">' + x[0] + '</div>' +
      '<div style="font-family:Bahnschrift;font-size:.86vw;color:#eaf6ff">' + x[1] + '</div></div>').join('') +
    '</div><div style="margin-top:1vh;display:flex;flex-direction:column;gap:.3vh">' +
    '<div class="pill bad" style="justify-content:space-between"><span>SLA 超时</span><span>1 单 · WO-1208-06</span></div>' +
    '<div class="pill warn" style="justify-content:space-between"><span>待派单</span><span>2 单</span></div>' +
    '<div class="pill ok" style="justify-content:space-between"><span>主动巡检发现</span><span>4 项</span></div></div>';
  document.getElementById('workTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:11%">编号</span><span class="cell" style="width:9%">优先级</span>' +
    '<span class="cell" style="width:11%">模块</span><span class="cell" style="width:22%">标题</span>' +
    '<span class="cell" style="flex:1">责任人 / 时限</span><span class="cell" style="width:11%">状态</span></div><div class="tbl-body">' +
    [['WO-1208-01', '紧急', '消防', '3F 东侧烟感报警处置', '黄*明 · 08:45', '处理中', 1],
     ['WO-1208-02', '紧急', '电梯', '2# 客梯困人救援', '粤电梯维保 · 08:50', '处理中', 1],
     ['WO-1208-03', '高', '充电', 'B1-03 过温停机检修', '李*强 · 12:00', '待派单', 2],
     ['WO-1208-04', '高', '污水', '曝气池 DO 偏低排查', '韦*成 · 14:00', '待处理', 2],
     ['WO-1208-05', '中', '门禁', 'B1 车库门长时间未关', '黄*明 · 16:00', '待处理', 2],
     ['WO-1208-06', '中', '监控', '北门相机画面偏移', '外包 · 已超时 2h', '超时', 1],
     ['WO-1208-07', '低', '能源', 'T3 表计通讯抖动', '李*强 · 明日', '待处理', 3],
     ['WO-1208-08', '低', '空调', '3# 冷机轮换建议', '能源主管 · 明日', '待处理', 3]].map(r =>
      '<div class="tbl-row"' + (r[6] === 1 ? ' style="background:rgba(255,77,94,.08)"' : '') + '>' +
      '<span class="cell" style="width:11%;color:#7d93bd;font-family:Bahnschrift">' + r[0] + '</span>' +
      '<span class="cell" style="width:9%">' + lvTag(r[1]) + '</span>' +
      '<span class="cell" style="width:11%;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:22%;color:#cfe3ff">' + r[3] + '</span>' +
      '<span class="cell" style="flex:1;color:#8fb0d8">' + r[4] + '</span>' +
      '<span class="cell" style="width:11%;color:' + (r[5] === '处理中' ? '#8cffc1' : r[5] === '超时' ? '#ff8a93' : '#ffd59a') + '">' + r[5] + '</span></div>').join('') + '</div>';
  drawLine('chWork', { labels: ['一','二','三','四','五','六','日'], max: 30, series: [
    { data: [6.2, 4.8, 7.4, 5.6, 8.2, 4.2, 5.1], color: '#00d4ff', bar: true }
  ]});
  drawDonut('dnWork', [['值班岗', 46, '#00d4ff'], ['维保外包', 32, '#ffa940'],
    ['能源主管', 14, '#00e676'], ['物业经理', 8, '#7c4dff']], { center: '19', unit: '在办' });
  document.getElementById('lgWork').innerHTML = legendHtml([['值班岗', 46, '#00d4ff'], ['维保外包', 32, '#ffa940'],
    ['能源主管', 14, '#00e676'], ['物业经理', 8, '#7c4dff']]);
}
"""


def _init_report():
    return r"""
function initReport() {
  document.getElementById('repTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:22%">报表</span><span class="cell" style="width:14%">周期</span>' +
    '<span class="cell" style="width:14%">格式</span><span class="cell" style="flex:1">最近生成</span>' +
    '<span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['能源日报', '每日', 'Excel + 邮件', '今日 08:00 · 已发 12 人', '成功'],
     ['能耗月报', '每月', 'PDF', '11-03 · 已归档', '成功'],
     ['安全事件月报', '每月', 'PDF', '11-05 · 已归档', '成功'],
     ['水质上报', '每 2h', 'JSON', '今日 08:00 · 第 4 次', '成功'],
     ['碳排台账', '每月', 'Excel', '11-30 · 待复核', '待复核'],
     ['设备完好率', '每季度', 'Excel', '10-08 · 已归档', '成功']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:22%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:14%;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="width:14%;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="flex:1;color:#8fb0d8">' + r[3] + '</span>' +
      '<span class="cell" style="width:14%;color:' + (r[4] === '成功' ? '#8cffc1' : '#ffd59a') + '">' + r[4] + '</span></div>').join('') + '</div>';
  drawLine('chRep', { labels: ['一','二','三','四','五','六','日'], max: 20, series: [
    { data: [6, 8, 7, 9, 6, 4, 5], color: '#00d4ff', bar: true }
  ]});
}
"""


def _init_role():
    return r"""
function initRole() {
  const mods = ['总控首页', '能源', '安全（消防/门禁/监控/车库）', '电梯', '空调', '污水', '充电', '工单', '报表', '设备台账', '权限管理'];
  const roles = ['物业经理', '能源主管', '值班岗', '维保外包'];
  const perm = [
    ['R', 'R', 'R', 'N'], ['R', 'RW', 'R', 'N'], ['R', 'R', 'R', 'N'],
    ['R', 'R', 'R', 'R'], ['R', 'RW', 'R', 'R'], ['R', 'RW', 'R', 'R'],
    ['R', 'RW', 'R', 'N'], ['RW', 'RW', 'RW', 'RW'], ['RW', 'R', 'N', 'N'],
    ['RW', 'R', 'N', 'N'], ['RW', 'N', 'N', 'N']
  ];
  document.getElementById('roleTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="flex:1.4">模块</span>' +
    roles.map(r => '<span class="cell" style="width:12%;text-align:center">' + r + '</span>').join('') + '</div>' +
    '<div class="tbl-body">' + mods.map((m, i) =>
      '<div class="tbl-row"><span class="cell" style="flex:1.4;color:#cfe3ff">' + m + '</span>' +
      perm[i].map(p => '<span class="cell" style="width:12%;text-align:center;font-family:Bahnschrift;color:' +
        (p === 'RW' ? '#8cffc1' : p === 'R' ? '#8fb0d8' : '#5a6b8c') + '">' + p + '</span>').join('') + '</div>').join('') +
    '</div><div style="display:flex;gap:1vw;font-size:.44vw;color:#5f7499;padding-top:.6vh">' +
    '<span>RW = 可读写/可处置</span><span>R = 只读</span><span>N = 无权限</span></div>';
  document.getElementById('auditTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:22%">时间</span><span class="cell" style="width:26%">操作人</span>' +
    '<span class="cell" style="flex:1">动作</span></div><div class="tbl-body">' +
    [['08:41', '黄*明', '确认火警'], ['08:38', '黄*明', '远程开门 B1'], ['08:22', '李*强', '导出能源日报'],
     ['07:58', '韦*成', '下发曝气池频率'], ['07:12', '外包-张', '查看工单 WO-06']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:22%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:26%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span></div>').join('') + '</div>';
}
"""


VIEW_WORK = {
    'key': 'plat-work', 'module': 'plat', 'title': '工单与巡检', 'group': '平台',
    'kpis': [
        {'t': '待处理工单', 'v': '3', 'u': '单', 'd': '紧急 2 · 高 2', 'ac': '#ff4d5e'},
        {'t': '处理中', 'v': '5', 'u': '单', 'd': '含超时 1 单', 'ac': '#ffa940'},
        {'t': '今日完成', 'v': '11', 'u': '单', 'd': '平均 42 分钟', 'ac': '#00e676'},
        {'t': 'SLA 达成', 'v': '94', 'u': '%', 'd': '目标 ≥ 90%', 'ac': '#00d4ff'},
        {'t': '巡检完成', 'v': '18/20', 'u': '项', 'd': '本月 · 漏检 0', 'ac': '#00d4ff'},
    ],
    'body': TPL_WORK, 'init': 'initWork',
}

VIEW_REPORT = {
    'key': 'plat-report', 'module': 'plat', 'title': '报表与上报', 'group': '平台',
    'kpis': [
        {'t': '报表模板', 'v': '6', 'u': '套', 'd': '日/月/季全覆盖', 'ac': '#00d4ff'},
        {'t': '本月生成', 'v': '38', 'u': '份', 'd': '成功 38 · 失败 0', 'ac': '#00e676'},
        {'t': '订阅人', 'v': '12', 'u': '人', 'd': '邮件 + 站内', 'ac': '#00d4ff'},
        {'t': '对外上报', 'v': '37', 'u': '条', 'd': '环保/消防/住建', 'ac': '#00d4ff'},
    ],
    'body': TPL_PLAT_REPORT, 'init': 'initReport',
}

VIEW_ROLE = {
    'key': 'plat-role', 'module': 'plat', 'title': '角色与权限', 'group': '平台',
    'kpis': [
        {'t': '角色', 'v': '4', 'u': '类', 'd': '业主端留二期', 'ac': '#00d4ff'},
        {'t': '账号', 'v': '27', 'u': '个', 'd': '内部 9 · 外包 18', 'ac': '#00d4ff'},
        {'t': '最小权限', 'v': '100', 'u': '%', 'd': '全部按模块授权', 'ac': '#00e676'},
        {'t': '今日审计', 'v': '42', 'u': '条', 'd': '异常 0', 'ac': '#00d4ff'},
    ],
    'body': TPL_PLAT_ROLE, 'init': 'initRole',
}


def make_hold(key, name, mod_name, batch='P0-2'):
    """为未实现子页生成占位视图"""
    body = (TPL_HOLD.replace('__TITLE__', name)
            .replace('__MODULE__', mod_name)
            .replace('__TAGS__',
                     '<span class="pill">%s</span><span class="pill">%s</span>'
                     '<span class="pill">需求矩阵已锁定</span>' % (batch, mod_name)))
    return {
        'key': key, 'module': None, 'title': name, 'group': '',
        'kpis': None,
        'body': body, 'init': None,
        'hold': True, 'batch': batch,
    }
