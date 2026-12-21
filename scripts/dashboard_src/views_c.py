# -*- coding: utf-8 -*-
"""视图：空调 / 污水 / 水质 / 门禁 / 监控 / 充电 / 车库 / 设备台账"""

TPL_AC = r"""
<div class="col-left">
  <div class="panel" style="flex:1.15">
    <div class="p-head"><div class="p-title">冷热源机组</div>
      <div class="p-extra"><span class="pill ok">2 运行 · 1 待机</span></div></div>
    <div class="p-body" id="acMachines" style="gap:.3vh"></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">末端环境</div>
      <div class="p-extra"><span class="pill warn">2 区偏热</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="acEnv"></div></div>
  </div>
</div>
<div class="col-center">
  <div class="panel hero" style="flex:1.5">
    <div class="p-head"><div class="p-title">冷源系统流程 · 实时状态</div>
      <div class="p-extra"><span class="pill">供 / 回 7.2 / 12.4 ℃</span><span class="pill ok">COP 5.42</span></div></div>
    <div class="p-body" style="padding-top:.2vh"><div class="plan-wrap" id="acFlow"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">冷负荷与 COP 趋势</div>
      <div class="p-extra"><span class="tag">今日 · kW</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chAc"></div></div>
  </div>
</div>
<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">能耗构成</div>
      <div class="p-extra"><span class="pill">今日 1,284 kWh</span></div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnAc"></div><div id="lgAc"></div></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">运行告警</div>
      <div class="p-extra"><span class="tag" onclick="go('ac-terminal')">末端 →</span></div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="pill warn" style="justify-content:space-between"><span>3# 冷机</span><span>待机 6 小时 · 建议轮换</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>4F 末端</span><span>室温 25.1℃ 高于设定 1.1℃</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>2# 冷却塔</span><span>风机电流偏高 4.2%</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>群控策略</span><span>时间表模式 · 运行中</span></div>
    </div>
  </div>
</div>
"""

TPL_WATER = r"""
<div class="col-left">
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">工艺参数</div>
      <div class="p-extra"><span class="pill ok">8 / 8 正常</span></div></div>
    <div class="p-body" id="waterParams" style="gap:.32vh"></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">气体与安全</div>
      <div class="p-extra"><span class="pill warn" id="gasTag">H₂S 正常</span></div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="kv"><span class="k">H₂S</span><span class="v" id="gasVal" style="color:#ffa940">4.2 ppm</span></div>
      <div class="kv"><span class="k">甲烷</span><span class="v">0.8 %LEL</span></div>
      <div class="kv"><span class="k">排风机</span><span class="v">1 / 2 运行</span></div>
      <div class="kv"><span class="k">有限空间</span><span class="v">作业审批 0 项</span></div>
      <div style="margin-top:auto"><div class="pill bad" style="text-align:center;padding:.5vh">气体超标触发声光 + 强制排风 + 禁止入场</div></div>
    </div>
  </div>
</div>
<div class="col-center">
  <div class="panel hero" style="flex:1.55">
    <div class="p-head"><div class="p-title">污水处理工艺流程</div>
      <div class="p-extra"><span class="pill">处理量 128.4 m³/h</span><span class="pill ok">出水达标</span></div></div>
    <div class="p-body" style="padding-top:.2vh"><div class="plan-wrap" id="waterFlow"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">设备运行</div>
      <div class="p-extra"><span class="tag" onclick="go('water-ctrl')">远程控制 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="waterDev"></div></div>
  </div>
</div>
<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">进出水趋势</div>
      <div class="p-extra"><span class="tag">今日 · m³/h</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chWater"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">今日运行摘要</div></div>
    <div class="p-body" id="waterSummary"></div>
  </div>
</div>
"""

TPL_WATER_Q = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">出水指标</div>
      <div class="p-extra"><span class="pill ok">达标</span></div></div>
    <div class="p-body" style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:.35vw">
      <div style="display:flex;flex-direction:column;min-height:0">
        <div class="chart-wrap" id="g1" style="flex:1"></div>
        <div style="text-align:center;font-size:.46vw;color:#7d93bd">COD mg/L</div></div>
      <div style="display:flex;flex-direction:column;min-height:0">
        <div class="chart-wrap" id="g2" style="flex:1"></div>
        <div style="text-align:center;font-size:.46vw;color:#7d93bd">氨氮 mg/L</div></div>
      <div style="display:flex;flex-direction:column;min-height:0">
        <div class="chart-wrap" id="g3" style="flex:1"></div>
        <div style="text-align:center;font-size:.46vw;color:#7d93bd">总磷 mg/L</div></div>
      <div style="display:flex;flex-direction:column;min-height:0">
        <div class="chart-wrap" id="g4" style="flex:1"></div>
        <div style="text-align:center;font-size:.46vw;color:#7d93bd">pH</div></div>
    </div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">阈值判定</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>COD ≤ 50</span><span id="codVal">38 mg/L</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>氨氮 ≤ 8</span><span>3.2 mg/L</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>总磷 ≤ 1.0</span><span>0.62 mg/L</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>pH 6-9</span><span>7.2</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>余氯</span><span>0.42 mg/L</span></div>
    </div>
  </div>
</div>
<div class="col-center">
  <div class="panel hero" style="flex:1.35">
    <div class="p-head"><div class="p-title">出水水质曲线 · 24 小时</div>
      <div class="p-extra"><span class="pill">阈值带 50 mg/L</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chQuality"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">留样与上报记录</div>
      <div class="p-extra"><span class="tag red" onclick="toast('已生成上报报文预览（演示）')">生成上报</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="qualityLog"></div></div>
  </div>
</div>
<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">达标率</div>
      <div class="p-extra"><span class="pill ok">99.2%</span></div></div>
    <div class="p-body" id="qualityRate"></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">合规上报</div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="kv"><span class="k">上传平台</span><span class="v">省环保平台 · HJ 212</span></div>
      <div class="kv"><span class="k">今日上报</span><span class="v">24 条 · 成功 24</span></div>
      <div class="kv"><span class="k">失败重试</span><span class="v">0 条</span></div>
      <div class="kv"><span class="k">台账完整率</span><span class="v">100%</span></div>
      <div style="margin-top:auto"><span class="mbtn no" style="display:block;text-align:center" onclick="toast('报文预览已打开（演示）')">查看报文预览</span></div>
    </div>
  </div>
</div>
"""

TPL_DOOR = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">通行概况</div>
      <div class="p-extra"><span class="pill ok">96 / 96 在线</span></div></div>
    <div class="p-body" id="doorStat"></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">开门方式</div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnDoor"></div><div id="lgDoor"></div></div></div>
  </div>
</div>
<div class="col-center">
  <div class="panel hero" style="flex:1.35">
    <div class="p-head"><div class="p-title">门禁点位 · 楼层分布</div>
      <div class="p-extra"><span class="pill bad">1 处静默报警</span></div></div>
    <div class="p-body" style="padding-top:.2vh"><div class="plan-wrap" id="doorPlan"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">实时通行记录</div>
      <div class="p-extra"><span class="tag" onclick="go('door-log')">记录查询 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="doorTbl"></div></div>
  </div>
</div>
<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">异常开门</div>
      <div class="p-extra"><span class="pill bad">3 条</span></div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="pill bad" style="justify-content:space-between"><span>3F 东消防门</span><span>胁迫码 08:36</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>B1 车库门</span><span>长时间未关 18 分</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>2F 财务室</span><span>尾随检测 1 次</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>双门互锁</span><span>正常</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>反潜回</span><span>已启用</span></div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">授权与访客</div>
      <div class="p-extra"><span class="tag" onclick="go('door-auth')">权限矩阵 →</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">授权人数</span><span class="v">1,286 人</span></div>
      <div class="kv"><span class="k">今日访客</span><span class="v">24 人 · 在园 6 人</span></div>
      <div class="kv"><span class="k">临时权限</span><span class="v">8 条 · 今日到期 2</span></div>
      <div class="kv"><span class="k">权限冲突</span><span class="v">0 条</span></div>
      <div style="margin-top:auto;display:flex;gap:.4vw">
        <span class="mbtn no" style="flex:1;text-align:center" onclick="toast('已生成访客邀约码 FK-2411（演示）')">邀约访客</span>
        <span class="mbtn go" style="flex:1;text-align:center" onclick="toast('一键全开已执行（演示，仅记录）')">紧急全开</span>
      </div>
    </div>
  </div>
</div>
"""

TPL_CCTV = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">点位在线</div>
      <div class="p-extra"><span class="pill warn">94 / 96</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="cctvList"></div></div>
  </div>
</div>
<div class="col-center">
  <div class="panel hero" style="flex:1.55">
    <div class="p-head"><div class="p-title">视频墙</div>
      <div class="p-extra" id="cctvTabs">
        <span class="tag" onclick="switchWall(this,1)">单屏</span>
        <span class="tag on" onclick="switchWall(this,4)">四宫格</span>
        <span class="tag" onclick="switchWall(this,9)">九宫格</span>
        <span class="pill">样例流 · 非真实视频</span></div></div>
    <div class="p-body" style="padding-bottom:.5vh"><div class="vgrid" id="wall"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">最近告警与抓拍</div>
      <div class="p-extra"><span class="tag" onclick="go('cctv-ai')">AI 分析 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="cctvAlarm"></div></div>
  </div>
</div>
<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">图像健康</div>
      <div class="p-extra"><span class="pill ok">98.4%</span></div></div>
    <div class="p-body" id="cctvHealth"></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">存储容量</div>
      <div class="p-extra"><span class="pill ok">可存 46 天</span></div></div>
    <div class="p-body">
      <div class="chart-wrap" id="chStore"></div>
      <div style="display:flex;justify-content:space-between;font-size:.5vw;color:#7d93bd;margin-top:.3vh">
        <span>已用 62.4 TB</span><span>总 86 TB</span></div>
    </div>
  </div>
</div>
"""

TPL_CHARGER = r"""
<div class="col-left">
  <div class="panel" style="flex:1.15">
    <div class="p-head"><div class="p-title">桩位分布 · B1</div>
      <div class="p-extra"><span class="pill">10 台 · 1 故障 1 离线</span></div></div>
    <div class="p-body"><div class="plan-wrap" id="chgPlan"></div></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">今日运营</div></div>
    <div class="p-body" id="chgStat"></div>
  </div>
</div>
<div class="col-center">
  <div class="panel hero" style="flex:1.35">
    <div class="p-head"><div class="p-title">十台充电桩 · 实时状态</div>
      <div class="p-extra"><span class="pill bad">B1-03 过温</span><span class="pill">利用率 68%</span></div></div>
    <div class="p-body" style="padding-bottom:.4vh"><div class="devcards" id="chgGrid" style="grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(2,1fr)"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">站点负荷曲线</div>
      <div class="p-extra"><span class="tag" onclick="go('charger-fee')">负荷控制 →</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chChg"></div></div>
  </div>
</div>
<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">今日订单</div>
      <div class="p-extra"><span class="pill ok">￥1,286</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="chgOrder"></div></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">安全联动</div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="pill ok" style="justify-content:space-between"><span>漏电保护</span><span>10 / 10 正常</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>烟感联动</span><span>已接入 · 待触发</span></div>
      <div class="pill" style="justify-content:space-between"><span>消防联动</span><span>火警 → 全站断电</span></div>
      <div style="margin-top:auto"><span class="mbtn no" style="display:block;text-align:center" onclick="toast('全站断电已执行（演示，仅记录）')">一键断电演练</span></div>
    </div>
  </div>
</div>
"""

TPL_PARKING = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">车位占用</div>
      <div class="p-extra"><span class="pill">210 个车位</span></div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnPark"></div><div id="lgPark"></div></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">通行效率</div></div>
    <div class="p-body" id="parkStat"></div>
  </div>
</div>
<div class="col-center">
  <div class="panel hero" style="flex:1.3">
    <div class="p-head"><div class="p-title">出入口通行 · 闸机状态</div>
      <div class="p-extra"><span class="pill ok">入口畅通</span><span class="pill bad">1 辆拦截</span></div></div>
    <div class="p-body">
      <div class="row" style="gap:.6vw;align-items:stretch;flex:1">
        <div style="flex:1;display:flex;flex-direction:column;gap:.4vh;justify-content:center">
          <div class="pill ok" style="justify-content:space-between"><span>入口道闸 1</span><span>抬起 · 通行中</span></div>
          <div class="pill ok" style="justify-content:space-between"><span>入场相机</span><span>识别率 98.6%</span></div>
          <div class="pill bad" style="justify-content:space-between"><span>入口道闸 2</span><span>拦截 · 黑名单</span></div>
          <div class="pill ok" style="justify-content:space-between"><span>出口道闸</span><span>待机</span></div>
        </div>
        <div class="vbox" style="flex:1.1"><div class="camwrap" data-cam="garage"></div>
          <div class="ln"><span>LPR-ENTRY-01 · 桂A·8K2Z6</span><span class="on">● 08:41:22</span></div></div>
      </div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">进出场流水</div>
      <div class="p-extra"><span class="tag" onclick="go('parking-fee')">收费规则 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="parkTbl"></div></div>
  </div>
</div>
<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">今日收费</div>
      <div class="p-extra"><span class="pill ok">￥2,640</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">临停收入</span><span class="v">￥1,840 · 268 笔</span></div>
      <div class="kv"><span class="k">月卡收入</span><span class="v">￥800 · 8 张续费</span></div>
      <div class="kv"><span class="k">夜间包段</span><span class="v">￥120 · 12 笔</span></div>
      <div class="kv"><span class="k">欠费补缴</span><span class="v">￥240 · 1 笔</span></div>
      <div class="kv"><span class="k">逃费率</span><span class="v" style="color:#8cffc1">0.4%</span></div>
    </div>
  </div>
  <div class="panel" style="flex:.8">
    <div class="p-head"><div class="p-title">设备状态</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>车牌相机</span><span>4 / 4 在线</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>道闸</span><span>4 / 4 正常</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>地感线圈</span><span>2 号需检修</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>余位屏</span><span>2 / 2 在线</span></div>
    </div>
  </div>
</div>
"""

TPL_PLAT_DEVICE = r"""
<div class="col-left" style="width:19%">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">模块筛选</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill" style="justify-content:space-between"><span>公共底座</span><span>8</span></div>
      <div class="pill" style="justify-content:space-between"><span>能源</span><span>142</span></div>
      <div class="pill" style="justify-content:space-between"><span>车库</span><span>38</span></div>
      <div class="pill" style="justify-content:space-between"><span>电梯</span><span>12</span></div>
      <div class="pill" style="justify-content:space-between"><span>空调</span><span>86</span></div>
      <div class="pill" style="justify-content:space-between"><span>污水</span><span>46</span></div>
      <div class="pill" style="justify-content:space-between"><span>门禁</span><span>118</span></div>
      <div class="pill" style="justify-content:space-between"><span>监控</span><span>96</span></div>
      <div class="pill" style="justify-content:space-between"><span>充电</span><span>10</span></div>
      <div class="pill" style="justify-content:space-between"><span>消防</span><span>64</span></div>
    </div>
  </div>
</div>
<div class="col-center">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">设备台账</div>
      <div class="p-extra"><span class="pill">612 台 · 分 57 类</span>
      <span class="tag" onclick="toast('已导出设备台账 CSV（演示）')">导出</span>
      <span class="tag" onclick="toast('协议模板：Modbus TCP 已套用（演示）')">协议模板</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="devTbl"></div></div>
  </div>
</div>
<div class="col-right" style="width:26%">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">协议接入分布</div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnProto"></div><div id="lgProto"></div></div></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">接入状态</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">在线设备</span><span class="v">612 台 · 96.4%</span></div>
      <div class="kv"><span class="k">离线设备</span><span class="v">22 台</span></div>
      <div class="kv"><span class="k">待接入</span><span class="v">0 台</span></div>
      <div class="kv"><span class="k">协议模板</span><span class="v">18 套 · 可复用</span></div>
      <div style="margin-top:auto"><div class="pill warn" style="text-align:center;padding:.5vh">改造项目第一变量：表计与主机是否开放协议</div></div>
    </div>
  </div>
</div>
"""


def _init_ac():
    return r"""
function initAc() {
  document.getElementById('acMachines').innerHTML = CHILLERS.map(c =>
    '<div class="devc"><div class="hd"><span class="dot" style="background:' +
    (c[2] === '运行' ? '#00e676' : '#ffd54f') + '"></span><span class="nm">' + c[1] + '</span>' +
    '<span class="st">' + c[2] + '</span></div>' +
    '<div class="vv">' + c[5] + '<small>COP</small>' +
    (c[3] !== '—' ? '<small style="margin-left:.5vw">' + c[3] + ' ℃</small>' : '') + '</div>' +
    '<div class="sb">' + (c[4] !== '0' ? c[4] + ' kW 输入功率' : '待机 · 建议轮换') + '</div></div>').join('');
  document.getElementById('acEnv').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:30%">区域</span><span class="cell" style="width:18%">温度</span>' +
    '<span class="cell" style="width:18%">湿度</span><span class="cell" style="flex:1">CO₂</span></div><div class="tbl-body">' +
    AC_ENV.map(e => '<div class="tbl-row"><span class="cell" style="width:30%;color:#cfe3ff">' + e[0] + '</span>' +
      '<span class="cell" style="width:18%;font-family:Bahnschrift;color:' + (e[4] === 'warn' ? '#ffa940' : '#eaf6ff') + '">' + e[1] + ' ℃</span>' +
      '<span class="cell" style="width:18%;font-family:Bahnschrift">' + e[2] + '%</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift">' + e[3] + ' ppm</span></div>').join('') + '</div>';
  drawAcFlow('acFlow');
  drawLine('chAc', { labels: ['0','4','8','12','16','20','24'], max: 480, series: [
    { data: [168, 142, 96, 386, 412, 328, 214], color: '#00d4ff', fill: true },
    { data: [172, 148, 104, 372, 398, 336, 224], color: '#7c4dff', dash: true, width: 1.3 }
  ]});
  drawDonut('dnAc', [['冷机', 58, '#00d4ff'], ['冷冻泵', 18, '#4fc3f7'], ['冷却塔', 12, '#26c6da'],
    ['末端风机', 9, '#7c4dff'], ['控制', 3, '#90a4ae']], { center: '1,284', unit: 'kWh 今日' });
  document.getElementById('lgAc').innerHTML = legendHtml([['冷机', 58, '#00d4ff'], ['冷冻泵', 18, '#4fc3f7'],
    ['冷却塔', 12, '#26c6da'], ['末端风机', 9, '#7c4dff'], ['控制', 3, '#90a4ae']]);
}
function drawAcFlow(id) {
  const b = box(id); if (!b) return;
  const NS = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('viewBox', '0 0 960 425');
  svg.setAttribute('preserveAspectRatio', 'xMidYMid meet');
  const defs = document.createElementNS(NS, 'defs');
  [['acArrC', '#00d4ff'], ['acArrO', '#ffa940'], ['acArrB', '#4fc3f7']].forEach(m => {
    const mk = document.createElementNS(NS, 'marker');
    mk.setAttribute('id', m[0]);
    mk.setAttribute('markerWidth', '9'); mk.setAttribute('markerHeight', '9');
    mk.setAttribute('refX', '7.6'); mk.setAttribute('refY', '3');
    mk.setAttribute('orient', 'auto'); mk.setAttribute('markerUnits', 'userSpaceOnUse');
    const p = document.createElementNS(NS, 'path');
    p.setAttribute('d', 'M0,0 L8,3 L0,6 Z'); p.setAttribute('fill', m[1]);
    mk.appendChild(p); defs.appendChild(mk);
  });
  svg.appendChild(defs);
  const node = (x, y, w, h, name, sub, color) => {
    const r = document.createElementNS(NS, 'rect');
    r.setAttribute('x', x); r.setAttribute('y', y); r.setAttribute('width', w); r.setAttribute('height', h);
    r.setAttribute('rx', 6); r.setAttribute('fill', 'rgba(10,32,70,.85)');
    r.setAttribute('stroke', color); r.setAttribute('stroke-width', 1.3);
    svg.appendChild(r);
    const t = document.createElementNS(NS, 'text');
    t.setAttribute('x', x + w / 2); t.setAttribute('y', y + h / 2 - 2);
    t.setAttribute('text-anchor', 'middle'); t.setAttribute('fill', '#eaf6ff');
    t.setAttribute('font-size', 13); t.setAttribute('font-weight', 600);
    t.textContent = name; svg.appendChild(t);
    const s = document.createElementNS(NS, 'text');
    s.setAttribute('x', x + w / 2); s.setAttribute('y', y + h / 2 + 15);
    s.setAttribute('text-anchor', 'middle'); s.setAttribute('fill', '#7d93bd');
    s.setAttribute('font-size', 10);
    s.textContent = sub; svg.appendChild(s);
  };
  // 管路：正交折线，仅在进入设备的末段加箭头
  const pipe = (d, color, marker, dash) => {
    const p = document.createElementNS(NS, 'path');
    p.setAttribute('d', d); p.setAttribute('fill', 'none');
    p.setAttribute('stroke', color); p.setAttribute('stroke-width', 1.7);
    p.setAttribute('stroke-linejoin', 'round'); p.setAttribute('stroke-linecap', 'round');
    p.setAttribute('opacity', .85);
    if (dash) p.setAttribute('stroke-dasharray', '6 4');
    if (marker) p.setAttribute('marker-end', 'url(#' + marker + ')');
    svg.appendChild(p);
  };
  const label = (x, y, txt, color, anchor) => {
    const t = document.createElementNS(NS, 'text');
    t.setAttribute('x', x); t.setAttribute('y', y);
    t.setAttribute('text-anchor', anchor || 'middle');
    t.setAttribute('fill', color); t.setAttribute('font-size', 10.5);
    t.textContent = txt; svg.appendChild(t);
  };
  // 设备
  node(30, 180, 140, 58, '冷水机组', 'CH-01 / 02 · 5.4 COP', '#00d4ff');
  node(205, 180, 140, 58, '冷冻水泵', '48.2 / 46.8 Hz', '#00d4ff');
  node(385, 46, 140, 58, '末端 AHU', '12 台 · 送风', '#00e676');
  node(385, 181, 140, 58, '末端风机盘管', '86 台 · 分区', '#00e676');
  node(385, 300, 140, 58, '末端温控', '4 区 · 24.6℃', '#00e676');
  node(585, 181, 120, 58, '回水集管', '12.4 ℃', '#ffa940');
  node(790, 46, 130, 58, '冷却塔', '2 台 · 32.6℃', '#4fc3f7');
  node(790, 181, 130, 58, '冷却水泵', '49.1 Hz', '#4fc3f7');
  // 冷冻供水：冷机 → 冷冻泵 → 供水立管 → 三组末端
  pipe('M170,209 H205', '#00d4ff', 'acArrC');
  pipe('M345,209 H362 V75 H385', '#00d4ff', 'acArrC');
  pipe('M345,209 H385', '#00d4ff', 'acArrC');
  pipe('M345,209 H362 V329 H385', '#00d4ff', 'acArrC');
  // 冷冻回水：三组末端 → 回水立管 → 集管 → 底部回水总管 → 冷机
  pipe('M525,75 H552', '#ffa940', null, true);
  pipe('M525,210 H552', '#ffa940', null, true);
  pipe('M525,329 H552', '#ffa940', null, true);
  pipe('M552,75 V329', '#ffa940', null, true);
  pipe('M552,210 H585', '#ffa940', 'acArrO', true);
  pipe('M645,239 V380 H140 V238', '#ffa940', 'acArrO', true);
  // 冷却水：冷却塔 → 冷却泵 → 底部冷却供水 → 冷机；冷机 → 顶部热水管 → 冷却塔
  pipe('M855,104 V181', '#4fc3f7', 'acArrB');
  pipe('M855,239 V408 H60 V238', '#4fc3f7', 'acArrB');
  pipe('M100,180 V24 H855 V46', '#4fc3f7', 'acArrB');
  // 温度标注
  label(262, 170, '7.2℃ 供水', 'rgba(0,212,255,.85)');
  label(330, 374, '12.4℃ 回水', 'rgba(255,169,64,.9)');
  label(500, 402, '冷却水供水 32.1℃', 'rgba(79,195,247,.75)');
  label(480, 18, '冷却回水 37.0℃', 'rgba(79,195,247,.75)');
  b.el.innerHTML = '';
  b.el.appendChild(svg);
}
"""


def _init_water():
    return r"""
function initWater() {
  document.getElementById('waterParams').innerHTML = WATER_PARAM.map(p =>
    '<div style="display:flex;align-items:center;gap:.4vw;font-size:.5vw">' +
    '<span style="width:4.6vw;flex:none;color:#cfe3ff">' + p[0] + '</span>' +
    '<span style="flex:1;height:.7vh;border-radius:4px;background:rgba(148,180,255,.1);overflow:hidden">' +
    '<span style="display:block;height:100%;width:' + p[6] + '%;background:' + p[5] + '"></span></span>' +
    '<span style="width:3.6vw;flex:none;text-align:right;font-family:Bahnschrift;color:#eaf6ff">' + p[1] + ' <span style="color:#5a6b8c;font-size:.44vw">' + p[2] + '</span></span></div>').join('');
  document.getElementById('waterDev').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:30%">设备</span><span class="cell" style="width:18%">状态</span>' +
    '<span class="cell" style="flex:1">电流 / 频率</span><span class="cell" style="width:14%">操作</span></div><div class="tbl-body">' +
    WATER_DEV.map(d => '<div class="tbl-row"><span class="cell" style="width:30%;color:#cfe3ff">' + d[0] + '</span>' +
      '<span class="cell" style="width:18%;color:' + (d[1] === '运行' ? '#8cffc1' : '#ffd59a') + '">● ' + d[1] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift">' + d[2] + ' ' + d[3] + '</span>' +
      '<span class="cell" style="width:14%"><span class="act" onclick="toast(\'' + d[0] + ' 启停指令已下发（演示，仅记录）\')">启停</span></span></div>').join('') + '</div>';
  drawWaterFlow('waterFlow');
  drawLine('chWater', { labels: ['0','4','8','12','16','20','24'], max: 160, series: [
    { data: [82, 76, 68, 124, 128, 112, 88], color: '#00d4ff', fill: true },
    { data: [80, 74, 66, 120, 124, 110, 86], color: '#00e676', dash: true, width: 1.2 }
  ]});
  document.getElementById('waterSummary').innerHTML = onlineHtml([
    ['处理水量达标', 92.1, '#00e676'], ['曝气池 DO 控制', 88.4, '#00d4ff'],
    ['设备在线率', 95.6, '#00d4ff'], ['吨水电耗', 78.2, '#ffa940'], ['出水达标率', 99.2, '#00e676']
  ]);
}
function drawWaterFlow(id) {
  const b = box(id); if (!b) return;
  const svg = svgEl('svg', { viewBox: '0 0 920 380', preserveAspectRatio: 'xMidYMid meet' }, null);
  const node = (x, y, w, h, name, sub, color) => {
    svgEl('rect', { x, y, width: w, height: h, rx: 6, fill: 'rgba(10,32,70,.8)', stroke: color, 'stroke-width': 1.2 }, svg);
    const t = svgEl('text', { x: x + w / 2, y: y + h / 2 - 1, 'text-anchor': 'middle', fill: '#eaf6ff', 'font-size': 12.5, 'font-weight': 600 }, svg);
    t.textContent = name;
    const s = svgEl('text', { x: x + w / 2, y: y + h / 2 + 15, 'text-anchor': 'middle', fill: '#7d93bd', 'font-size': 9.5 }, svg);
    s.textContent = sub;
  };
  node(20, 150, 100, 60, '进水', '128.4 m³/h', '#00d4ff');
  node(150, 150, 100, 60, '格栅机', '运行 · 8.4A', '#00e676');
  node(280, 150, 110, 60, '调节池', '液位 3.62m', '#00d4ff');
  node(420, 150, 100, 60, '提升泵', '1 运 1 备', '#00e676');
  node(550, 150, 110, 60, '曝气池', 'DO 2.4mg/L', '#00e676');
  node(690, 150, 100, 60, 'MBR 膜组', '-32.4kPa', '#00e676');
  node(810, 90, 90, 60, '消毒', '余氯 0.42', '#00e676');
  node(810, 210, 90, 60, '出水', 'COD 38', '#00e676');
  // 旁路：污泥
  node(550, 280, 110, 56, '污泥脱水', '待机', '#ffd54f');
  node(420, 280, 100, 56, '加药间', '4.2 L/h', '#00d4ff');
  const arrow = (x1, y1, x2, y2, color, dash) => {
    svgEl('line', { x1, y1, x2, y2, stroke: color, 'stroke-width': 1.5, 'stroke-dasharray': dash ? '6 4' : '', opacity: .8 }, svg);
    const ang = Math.atan2(y2 - y1, x2 - x1);
    svgEl('path', {
      d: 'M' + x2 + ',' + y2 + ' L' + (x2 - 6 * Math.cos(ang - 0.4)) + ',' + (y2 - 6 * Math.sin(ang - 0.4)) +
        ' M' + x2 + ',' + y2 + ' L' + (x2 - 6 * Math.cos(ang + 0.4)) + ',' + (y2 - 6 * Math.sin(ang + 0.4)),
      stroke: color, 'stroke-width': 1.5, fill: 'none'
    }, svg);
  };
  arrow(120, 180, 150, 180, '#00d4ff');
  arrow(250, 180, 280, 180, '#00d4ff');
  arrow(390, 180, 420, 180, '#00d4ff');
  arrow(520, 180, 550, 180, '#00d4ff');
  arrow(660, 180, 690, 180, '#00d4ff');
  arrow(790, 175, 810, 120, '#00e676');
  arrow(790, 190, 810, 240, '#00e676');
  arrow(605, 210, 605, 280, '#ffd54f', true);
  arrow(520, 250, 520, 280, '#00d4ff', true);
  const t = svgEl('text', { x: 460, y: 60, 'text-anchor': 'middle', fill: 'rgba(0,212,255,.6)', 'font-size': 11, 'letter-spacing': 3 }, svg);
  t.textContent = '主  工  艺  流  程  ·  进  水  →  出  水';
  b.el.innerHTML = '';
  b.el.appendChild(svg);
}
"""


def _init_waterq():
    return r"""
function initWaterQuality() {
  drawGauge('g1', 38, 50, { unit: 'mg/L', color: '#00e676' });
  drawGauge('g2', 3.2, 8, { unit: 'mg/L', color: '#00e676' });
  drawGauge('g3', 0.62, 1.0, { unit: 'mg/L', color: '#00e676' });
  drawGauge('g4', 7.2, 14, { unit: 'pH', color: '#00d4ff' });
  drawLine('chQuality', { labels: ['0','4','8','12','16','20','24'], max: 60,
    threshold: { value: 50, label: '限值 50' },
    series: [{ data: [32, 30, 34, 41, 44, 38, 36], color: '#00e676', fill: true, width: 2 }] });
  document.getElementById('qualityLog').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:16%">时间</span><span class="cell" style="width:20%">项目</span>' +
    '<span class="cell" style="flex:1">结果</span><span class="cell" style="width:16%">留样</span></div><div class="tbl-body">' +
    [['08:00', 'COD', '38 mg/L · 达标', '是'], ['08:00', '氨氮', '3.2 mg/L · 达标', '是'],
     ['06:00', 'COD', '44 mg/L · 达标', '否'], ['06:00', '总磷', '0.68 mg/L · 达标', '否'],
     ['04:00', 'COD', '36 mg/L · 达标', '否']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:16%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:20%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:16%;color:' + (r[3] === '是' ? '#8cffc1' : '#7d93bd') + '">' + r[3] + '</span></div>').join('') + '</div>';
  document.getElementById('qualityRate').innerHTML = onlineHtml([
    ['COD 达标率', 99.4, '#00e676'], ['氨氮达标率', 99.1, '#00e676'],
    ['总磷达标率', 98.8, '#00e676'], ['pH 达标率', 100, '#00e676'],
    ['在线仪表完好', 96.2, '#00d4ff']
  ]);
}
"""


def _init_door():
    return r"""
function initDoor() {
  document.getElementById('doorStat').innerHTML =
    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:.4vw">' +
    [['今日通行', '1,842 人次'], ['通行成功率', '98.2%'], ['平均开门', '1.6 秒'], ['在线控制器', '96 / 96']]
      .map(x => '<div style="padding:.5vh .5vw;border-radius:5px;background:rgba(16,38,86,.6);border:1px solid rgba(148,180,255,.14)">' +
        '<div style="font-size:.46vw;color:#7d93bd">' + x[0] + '</div>' +
        '<div style="font-family:Bahnschrift;font-size:.82vw;color:#eaf6ff">' + x[1] + '</div></div>').join('') +
    '</div><div style="margin-top:1vh;display:flex;flex-direction:column;gap:.3vh">' +
    '<div class="pill ok" style="justify-content:space-between"><span>控制器</span><span>96 / 96 在线</span></div>' +
    '<div class="pill bad" style="justify-content:space-between"><span>胁迫码</span><span>1 次 · 3F 东门</span></div>' +
    '<div class="pill warn" style="justify-content:space-between"><span>门长时间未关</span><span>1 次 · B1</span></div>' +
    '<div class="pill ok" style="justify-content:space-between"><span>尾随检测</span><span>1 次 · 已处置</span></div></div>';
  drawDonut('dnDoor', [['人脸', 46, '#00d4ff'], ['刷卡', 32, '#4fc3f7'], ['二维码', 14, '#00e676'],
    ['远程', 5, '#ffa940'], ['密码', 3, '#7c4dff']], { center: '1,842', unit: '人次' });
  document.getElementById('lgDoor').innerHTML = legendHtml([['人脸', 46, '#00d4ff'], ['刷卡', 32, '#4fc3f7'],
    ['二维码', 14, '#00e676'], ['远程', 5, '#ffa940'], ['密码', 3, '#7c4dff']]);
  drawDoorPlan('doorPlan');
  document.getElementById('doorTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:10%">时间</span><span class="cell" style="width:20%">点位</span>' +
    '<span class="cell" style="width:14%">方式</span><span class="cell" style="width:16%">人员</span>' +
    '<span class="cell" style="flex:1">结果</span></div><div class="tbl-body">' +
    DOOR_ROWS.map(r => '<div class="tbl-row"' + (r[5].indexOf('报警') >= 0 ? ' style="background:rgba(255,77,94,.1)"' : '') + '>' +
      '<span class="cell" style="width:10%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:20%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="width:14%;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:16%;color:#9db4dd">' + r[3] + '</span>' +
      '<span class="cell" style="flex:1;color:' + (r[5].indexOf('放行') >= 0 ? '#8cffc1' : '#ff8a93') + '">' + r[5] + '</span></div>').join('') + '</div>';
}
function drawDoorPlan(id) {
  const b = box(id); if (!b) return;
  const svg = svgEl('svg', { viewBox: '0 0 900 360', preserveAspectRatio: 'xMidYMid meet' }, null);
  const floors = ['3F', '2F', '1F', 'B1'];
  floors.forEach((f, i) => {
    const y = 20 + i * 82;
    svgEl('rect', { x: 40, y, width: 800, height: 62, rx: 6, fill: 'rgba(10,30,64,.7)', stroke: 'rgba(148,180,255,.18)' }, svg);
    const t = svgEl('text', { x: 56, y: y + 36, fill: '#8fa8cf', 'font-size': 14, 'font-family': 'Bahnschrift' }, svg);
    t.textContent = f;
    const doors = [['大堂闸机', 'ok'], ['东门', 'ok'], ['西门', 'ok'], ['电梯厅', 'ok'], ['消防门', f === '3F' ? 'alarm' : 'ok']];
    doors.forEach((d, j) => {
      const x = 130 + j * 140;
      const color = d[1] === 'alarm' ? '#ff4d5e' : '#00e676';
      svgEl('rect', { x, y: y + 16, width: 90, height: 30, rx: 4, fill: 'rgba(6,20,48,.9)', stroke: color, 'stroke-width': 1 }, svg);
      const dt = svgEl('text', { x: x + 45, y: y + 35, 'text-anchor': 'middle', fill: d[1] === 'alarm' ? '#ff9ba3' : '#8cffc1', 'font-size': 11 }, svg);
      dt.textContent = d[0];
      if (d[1] === 'alarm') {
        svgEl('circle', { cx: x + 84, cy: y + 22, r: 4, fill: '#ff4d5e', class: 'pulse' }, svg);
      }
    });
  });
  b.el.innerHTML = '';
  b.el.appendChild(svg);
}
"""


def _init_cctv():
    return r"""
function switchWall(el, n) {
  $$('#cctvTabs .tag').forEach(t => t.classList.remove('on'));
  el.classList.add('on');
  state.cctvLayout = n;
  buildWall();
}
function buildWall() {
  const wall = document.getElementById('wall');
  if (!wall) return;
  const n = state.cctvLayout;
  const cols = n === 1 ? 1 : n === 4 ? 2 : 3;
  const kinds = ['lobby', 'perimeter', 'garage', 'corridor', 'corridor', 'lift', 'plant', 'plant', 'perimeter'];
  const names = ['1F 大堂', '北门周界', 'B1 车库入口', '3F 走廊', '3F 东侧走廊', '电梯轿厢 1#', '充电区', '污水站', '屋顶全景'];
  wall.style.gridTemplateColumns = 'repeat(' + cols + ',1fr)';
  wall.style.gridTemplateRows = 'repeat(' + (n === 1 ? 1 : n === 4 ? 2 : 3) + ',1fr)';
  wall.innerHTML = Array.from({ length: n }, (_, i) =>
    '<div class="vbox' + (i === 1 && DEMO_FLAGS.cctv ? ' alarm' : '') + '" id="vbox-' + i + '">' +
    (i === 1 && DEMO_FLAGS.cctv ? '<div class="xhair"></div>' : '') +
    '<div class="camwrap" data-cam="' + kinds[i] + '"></div>' +
    '<div class="ln"><span>CAM-' + (i + 1) + ' ' + names[i] + '</span><span class="on">● REC</span></div></div>').join('');
  try { initCams(wall); } catch (e) { }
}
function initCctv() {
  document.getElementById('cctvList').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:38%">点位</span><span class="cell" style="width:22%">类型</span>' +
    '<span class="cell" style="flex:1">状态</span></div><div class="tbl-body">' +
    CCTV_POINTS.map(p => '<div class="tbl-row"><span class="cell" style="width:38%;color:#cfe3ff">' + p[0] + '</span>' +
      '<span class="cell" style="width:22%;color:#9db4dd">' + p[1] + '</span>' +
      '<span class="cell" style="flex:1;color:' + (p[2] === '在线' ? '#8cffc1' : '#ff8a93') + '">● ' + p[2] + '</span></div>').join('') + '</div>';
  buildWall();
  document.getElementById('cctvAlarm').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:12%">时间</span><span class="cell" style="width:26%">点位</span>' +
    '<span class="cell" style="flex:1">事件</span><span class="cell" style="width:16%">处置</span></div><div class="tbl-body">' +
    [['07:12', '北门周界', '区域徘徊 42 秒', '已派岗'], ['06:48', '充电区', '人员聚集 5 人', '已劝离'],
     ['05:30', 'B1 车库入口', '遗留物 1 件', '已清除'], ['04:12', '屋顶', '画面偏移', '待检修']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:12%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:26%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:16%;color:#8fb0d8">' + r[3] + '</span></div>').join('') + '</div>';
  document.getElementById('cctvHealth').innerHTML = onlineHtml([
    ['在线率', 97.9, '#00d4ff'], ['图像清晰度', 98.6, '#00e676'],
    ['遮挡检测', 99.2, '#00e676'], ['录像完好', 96.4, '#00d4ff'], ['国标接入', 94.8, '#ffa940']
  ]);
  drawLine('chStore', { labels: ['1','5','9','13','17','21','25','29'], max: 90, series: [
    { data: [42, 46, 51, 56, 58, 60, 62, 62.4], color: '#0091ea', fill: true, width: 2 }
  ]});
}
"""


def _init_charger():
    return r"""
function initCharger() {
  document.getElementById('chgGrid').innerHTML = CHARGERS.map(c => {
    const isBad = (DEMO_FLAGS.charger && c[0] === 'B1-03') || c[2] === '故障';
    const color = isBad ? '#ff4d5e' : c[2] === '离线' ? '#8b9bb8' : c[2] === '充电中' ? '#00d4ff' : '#00e676';
    return '<div class="devc' + (isBad ? ' alarm' : '') + '" id="chg-' + c[0] + '">' +
      '<div class="hd"><span class="dot" style="background:' + color + '"></span>' +
      '<span class="nm">' + c[0] + '</span><span class="st">' + (isBad ? '过温 78℃' : c[2]) + '</span></div>' +
      '<div class="vv">' + (c[3] === '0' ? '—' : c[3]) + '<small>' + (c[3] === '0' ? '空闲' : 'kW') + '</small></div>' +
      '<div class="sb">' + c[1] + ' · ' + c[4] + '</div></div>';
  }).join('');
  document.getElementById('chgStat').innerHTML =
    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:.35vw">' +
    [['今日订单', '42 笔'], ['充电量', '286 kWh'], ['收入', '￥1,286'], ['利用率', '68%']].map(x =>
      '<div style="padding:.4vh .45vw;border-radius:5px;background:rgba(16,38,86,.6);border:1px solid rgba(148,180,255,.14)">' +
      '<div style="font-size:.44vw;color:#7d93bd">' + x[0] + '</div>' +
      '<div style="font-family:Bahnschrift;font-size:.8vw;color:#eaf6ff">' + x[1] + '</div></div>').join('') +
    '</div><div class="pill warn" style="margin-top:.8vh;text-align:center">占位收费 0.5 元/分钟 · 单次封顶 30 元</div>';
  drawLine('chChg', { labels: ['0','4','8','12','16','20','24'], max: 260, threshold: { value: 220, label: '站点上限 220kW' },
    series: [{ data: [0, 0, 84, 92, 68, 142, 166], color: '#ffa940', fill: true, width: 2 }] });
  document.getElementById('chgOrder').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:24%">桩</span><span class="cell" style="width:22%">电量</span>' +
    '<span class="cell" style="flex:1">金额</span></div><div class="tbl-body">' +
    [['B1-02', '18.6 kWh', '￥16.4'], ['B1-04', '42.8 kWh', '￥38.2'], ['B1-05', '21.4 kWh', '￥18.8'],
     ['B2-01', '36.2 kWh', '￥32.6'], ['B2-03', '14.8 kWh', '￥12.4']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:24%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:22%;font-family:Bahnschrift">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift;color:#8cffc1">' + r[2] + '</span></div>').join('') + '</div>';
  drawChgPlan('chgPlan');
}
function drawChgPlan(id) {
  const b = box(id); if (!b) return;
  const svg = svgEl('svg', { viewBox: '0 0 520 300', preserveAspectRatio: 'xMidYMid meet' }, null);
  svgEl('rect', { x: 10, y: 10, width: 500, height: 280, rx: 8, fill: 'rgba(6,20,48,.6)', stroke: 'rgba(0,174,255,.25)' }, svg);
  const t = svgEl('text', { x: 260, y: 32, 'text-anchor': 'middle', fill: 'rgba(140,180,230,.6)', 'font-size': 12, 'letter-spacing': 4 }, svg);
  t.textContent = 'B1  充  电  区';
  const slots = 5;
  for (let i = 0; i < slots; i++) {
    const x = 40 + i * 92;
    svgEl('rect', { x, y: 60, width: 74, height: 110, rx: 4, fill: 'rgba(12,30,64,.8)', stroke: 'rgba(148,180,255,.2)' }, svg);
    const name = CHARGERS[i][0];
    const color = i === 2 ? '#ff4d5e' : CHARGERS[i][2] === '充电中' ? '#00d4ff' : '#00e676';
    svgEl('rect', { x: x + 20, y: 88, width: 34, height: 54, rx: 5, fill: 'rgba(6,20,48,.9)', stroke: color, 'stroke-width': 1.4 }, svg);
    svgEl('circle', { cx: x + 37, cy: 78, r: 3.4, fill: color }, svg);
    const nt = svgEl('text', { x: x + 37, y: 190, 'text-anchor': 'middle', fill: '#cfe3ff', 'font-size': 11 }, svg);
    nt.textContent = name;
    const st = svgEl('text', { x: x + 37, y: 206, 'text-anchor': 'middle', fill: color, 'font-size': 10 }, svg);
    st.textContent = i === 2 ? '故障' : CHARGERS[i][2];
  }
  svgEl('rect', { x: 40, y: 236, width: 440, height: 36, rx: 4, fill: 'rgba(0,120,255,.08)', stroke: 'rgba(0,212,255,.2)' }, svg);
  const dt = svgEl('text', { x: 260, y: 259, 'text-anchor': 'middle', fill: 'rgba(140,180,230,.6)', 'font-size': 11, 'letter-spacing': 3 }, svg);
  dt.textContent = '配  电  柜  ·  站  点  总  负  荷  186 / 220  kW';
  b.el.innerHTML = '';
  b.el.appendChild(svg);
}
"""


def _init_parking():
    return r"""
function initParking() {
  drawDonut('dnPark', [['已占用', 164, '#00d4ff'], ['空闲', 46, '#00e676']], { center: '164', unit: '已占 78%' });
  document.getElementById('lgPark').innerHTML =
    '<div class="share-legend"><div class="sl-row"><span class="sl-dot" style="background:#00d4ff"></span>' +
    '<span class="sl-name">已占用</span><span class="sl-val">164 个</span></div>' +
    '<div class="sl-row"><span class="sl-dot" style="background:#00e676"></span>' +
    '<span class="sl-name">空闲</span><span class="sl-val">46 个</span></div>' +
    '<div class="sl-row"><span class="sl-dot" style="background:#ffa940"></span>' +
    '<span class="sl-name">月卡固定</span><span class="sl-val">82 个</span></div>' +
    '<div class="sl-row"><span class="sl-dot" style="background:#7d93bd"></span>' +
    '<span class="sl-name">临停</span><span class="sl-val">128 个</span></div></div>';
  document.getElementById('parkStat').innerHTML = onlineHtml([
    ['车牌识别率', 98.6, '#00e676'], ['平均通行速度', 62, '#00d4ff'],
    ['车位周转率', 78, '#00d4ff'], ['余位准确率', 96, '#00e676'], ['逃费率', 4, '#ffa940']
  ]);
  document.getElementById('parkTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:12%">时间</span><span class="cell" style="width:20%">车牌</span>' +
    '<span class="cell" style="width:12%">类型</span><span class="cell" style="width:12%">方向</span>' +
    '<span class="cell" style="flex:1">结果</span></div><div class="tbl-body">' +
    PARK_ROWS.map(r => '<div class="tbl-row"' + (r[4] === '拦截' || r[4] === '人工放行' ? ' style="background:rgba(255,169,64,.08)"' : '') + '>' +
      '<span class="cell" style="width:12%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:20%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="width:12%;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:12%;color:#9db4dd">' + r[3] + '</span>' +
      '<span class="cell" style="flex:1;color:' + (r[4] === '放行' ? '#8cffc1' : r[4] === '拦截' ? '#ff8a93' : '#ffd59a') + '">' + r[4] + ' · ' + r[5] + '</span></div>').join('') + '</div>';
}
"""


def _init_device():
    return r"""
function initDevice() {
  const rows = [
    ['EM-T1', '总表 T1', '能源', '电表', 'DL/T645', '在线', '99.8%'],
    ['EM-AC2', '2# 冷机电表', '能源', '电表', 'Modbus TCP', '在线', '99.2%'],
    ['FAS-01', '火灾报警控制器', '消防', '报警主机', '厂商私有', '在线', '99.6%'],
    ['L2-GW', '2# 客梯网关', '电梯', '物联网网关', '厂商协议', '在线', '96.8%'],
    ['BA-01', '楼宇自控主机', '空调', 'BA/BMS', 'BACnet/IP', '在线', '98.4%'],
    ['PLC-W1', '污水站 PLC', '污水', 'PLC', 'Modbus TCP', '在线', '99.1%'],
    ['ACS-01', '门禁控制器组', '门禁', '门禁控制器', 'OSDP', '在线', '98.6%'],
    ['NVR-01', '视频存储 NVR', '监控', 'NVR', 'GB/T 28181', '在线', '97.2%'],
    ['CSMS-01', '充电桩 CSMS', '充电', 'OCPP 网关', 'OCPP 1.6J', '在线', '99.4%'],
    ['LPR-02', '入口车牌相机', '车库', '识别相机', '厂商 SDK', '离线', '0%']
  ];
  document.getElementById('devTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:9%">编号</span><span class="cell" style="width:20%">设备</span>' +
    '<span class="cell" style="width:8%">模块</span><span class="cell" style="width:13%">类别</span>' +
    '<span class="cell" style="width:14%">协议</span><span class="cell" style="flex:1">状态</span>' +
    '<span class="cell" style="width:10%">在线率</span></div><div class="tbl-body">' +
    rows.map(r => '<div class="tbl-row"><span class="cell" style="width:9%;color:#7d93bd;font-family:Bahnschrift">' + r[0] + '</span>' +
      '<span class="cell" style="width:20%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="width:8%;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:13%;color:#9db4dd">' + r[3] + '</span>' +
      '<span class="cell" style="width:14%;color:#8fb0d8;font-family:Bahnschrift">' + r[4] + '</span>' +
      '<span class="cell" style="flex:1;color:' + (r[5] === '在线' ? '#8cffc1' : '#ff8a93') + '">● ' + r[5] + '</span>' +
      '<span class="cell" style="width:10%;font-family:Bahnschrift">' + r[6] + '</span></div>').join('') + '</div>';
  drawDonut('dnProto', [['Modbus', 42, '#00d4ff'], ['BACnet', 18, '#4fc3f7'], ['GB28181', 14, '#00e676'],
    ['OCPP', 8, '#ffa940'], ['DL/T645', 10, '#7c4dff'], ['私有/SDK', 8, '#90a4ae']], { center: '18', unit: '套模板' });
  document.getElementById('lgProto').innerHTML = legendHtml([['Modbus', 42, '#00d4ff'], ['BACnet', 18, '#4fc3f7'],
    ['GB28181', 14, '#00e676'], ['OCPP', 8, '#ffa940'], ['DL/T645', 10, '#7c4dff'], ['私有/SDK', 8, '#90a4ae']]);
}
"""

VIEW_AC = {
    'key': 'ac', 'module': 'ac', 'title': '空调机房', 'group': '设施',
    'kpis': [
        {'t': '冷机运行', 'v': '2/3', 'u': '台', 'd': '1 台待机 6 小时', 'ac': '#00e676'},
        {'t': '平均 COP', 'v': '5.40', 'u': '', 'd': '目标 ≥ 5.0 · 达标', 'ac': '#00e676'},
        {'t': '供回水温', 'v': '7.2/12.4', 'u': '℃', 'd': '温差 5.2℃ · 正常', 'ac': '#00d4ff'},
        {'t': '今日用电', 'v': '1,284', 'u': 'kWh', 'd': '同比 ↓ 4.2%', 'ac': '#00d4ff'},
        {'t': '末端达标', 'v': '96.2', 'u': '%', 'd': '2 区偏热', 'ac': '#ffa940'},
    ],
    'body': TPL_AC, 'init': 'initAc',
}

VIEW_WATER = {
    'key': 'water', 'module': 'water', 'title': '工艺总控', 'group': '设施',
    'kpis': [
        {'t': '进水流量', 'v': '128.4', 'u': 'm³/h', 'd': '设计 150 · 负荷 86%', 'ac': '#00d4ff'},
        {'t': '出水达标率', 'v': '99.2', 'u': '%', 'd': '今日 0 次超标', 'ac': '#00e676'},
        {'t': '设备在线', 'v': '44/46', 'u': '台', 'd': '2 台待机', 'ac': '#00d4ff'},
        {'t': 'H₂S 浓度', 'v': '4.2', 'u': 'ppm', 'd': '阈值 10 · 正常', 'ac': '#ffa940'},
        {'t': '今日处理量', 'v': '1,842', 'u': 'm³', 'd': '吨水电耗 0.36kWh', 'ac': '#00d4ff'},
    ],
    'body': TPL_WATER, 'init': 'initWater',
}

VIEW_WATER_Q = {
    'key': 'water-quality', 'module': 'water', 'title': '出水水质', 'group': '设施',
    'kpis': [
        {'t': 'COD', 'v': '38', 'u': 'mg/L', 'd': '限值 50 · 达标', 'ac': '#00e676'},
        {'t': '氨氮', 'v': '3.2', 'u': 'mg/L', 'd': '限值 8 · 达标', 'ac': '#00e676'},
        {'t': '总磷', 'v': '0.62', 'u': 'mg/L', 'd': '限值 1.0 · 达标', 'ac': '#00e676'},
        {'t': 'pH', 'v': '7.2', 'u': '', 'd': '区间 6-9 · 正常', 'ac': '#00d4ff'},
        {'t': '今日上报', 'v': '24', 'u': '条', 'd': 'HJ 212 · 全部成功', 'ac': '#00d4ff'},
    ],
    'body': TPL_WATER_Q, 'init': 'initWaterQuality',
}

VIEW_DOOR = {
    'key': 'door', 'module': 'door', 'title': '通行总控', 'group': '安全',
    'kpis': [
        {'t': '控制器在线', 'v': '96/96', 'u': '', 'd': '全域无离线', 'ac': '#00e676'},
        {'t': '今日通行', 'v': '1,842', 'u': '人次', 'd': '高峰 08:30-09:00', 'ac': '#00d4ff'},
        {'t': '通行成功率', 'v': '98.2', 'u': '%', 'd': '拒绝 32 次', 'ac': '#00d4ff'},
        {'t': '异常开门', 'v': '3', 'u': '次', 'd': '胁迫 1 · 尾随 1', 'ac': '#ff4d5e'},
        {'t': '在园访客', 'v': '6', 'u': '人', 'd': '今日到访 24 人', 'ac': '#ffa940'},
    ],
    'body': TPL_DOOR, 'init': 'initDoor',
}

VIEW_CCTV = {
    'key': 'cctv', 'module': 'cctv', 'title': '视频总控', 'group': '安全',
    'kpis': [
        {'t': '接入点位', 'v': '96', 'u': '路', 'd': '在线 94 · 离线 2', 'ac': '#00d4ff'},
        {'t': '视频在线率', 'v': '97.9', 'u': '%', 'd': '离线 2 路已派单', 'ac': '#00d4ff'},
        {'t': '今日告警', 'v': '4', 'u': '条', 'd': '周界 2 · 遗留物 1', 'ac': '#ff4d5e'},
        {'t': '可存储天数', 'v': '46', 'u': '天', 'd': '已用 62.4 / 86 TB', 'ac': '#00e676'},
        {'t': '录像完好率', 'v': '96.4', 'u': '%', 'd': '巡检 3 处缺失', 'ac': '#ffa940'},
    ],
    'body': TPL_CCTV, 'init': 'initCctv',
}

VIEW_CHARGER = {
    'key': 'charger', 'module': 'charger', 'title': '充电总控', 'group': '能源',
    'kpis': [
        {'t': '充电桩', 'v': '10', 'u': '台', 'd': '交流 7 · 直流 3', 'ac': '#00d4ff'},
        {'t': '可用率', 'v': '80', 'u': '%', 'd': '1 故障 · 1 离线', 'ac': '#ffa940'},
        {'t': '今日充电量', 'v': '286', 'u': 'kWh', 'd': '订单 42 笔', 'ac': '#00d4ff'},
        {'t': '今日收入', 'v': '1,286', 'u': '元', 'd': '服务费 0.6 元/度', 'ac': '#00e676'},
        {'t': '站点负荷', 'v': '186/220', 'u': 'kW', 'd': '安全余量 34kW', 'ac': '#ffa940'},
    ],
    'body': TPL_CHARGER, 'init': 'initCharger',
}

VIEW_PARKING = {
    'key': 'parking', 'module': 'parking', 'title': '车库总控', 'group': '安全',
    'kpis': [
        {'t': '车位总数', 'v': '210', 'u': '个', 'd': '空闲 46 · 占用 78%', 'ac': '#00d4ff'},
        {'t': '今日入场', 'v': '186', 'u': '辆', 'd': '临停 128 · 月卡 58', 'ac': '#00d4ff'},
        {'t': '识别率', 'v': '98.6', 'u': '%', 'd': '人工介入 3 次', 'ac': '#00e676'},
        {'t': '今日收费', 'v': '2,640', 'u': '元', 'd': '临停 1,840 · 月卡 800', 'ac': '#00e676'},
        {'t': '拦截', 'v': '1', 'u': '辆', 'd': '黑名单 · 欠费 240 元', 'ac': '#ff4d5e'},
    ],
    'body': TPL_PARKING, 'init': 'initParking',
}

VIEW_DEVICE = {
    'key': 'plat-device', 'module': 'plat', 'title': '设备台账与接入', 'group': '平台',
    'kpis': [
        {'t': '设备总数', 'v': '612', 'u': '台', 'd': '57 类 · 9 模块', 'ac': '#00d4ff'},
        {'t': '在线设备', 'v': '590', 'u': '台', 'd': '在线率 96.4%', 'ac': '#00e676'},
        {'t': '接入协议', 'v': '18', 'u': '套', 'd': '模板可复用', 'ac': '#00d4ff'},
        {'t': '待接入', 'v': '0', 'u': '台', 'd': '本期全部虚拟点位', 'ac': '#00d4ff'},
    ],
    'body': TPL_PLAT_DEVICE, 'init': 'initDevice',
}
