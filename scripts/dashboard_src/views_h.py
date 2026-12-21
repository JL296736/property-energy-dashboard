# -*- coding: utf-8 -*-
"""第三批：运维与补齐 9 屏"""

TPL_POINT = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">点位规模</div>
      <div class="p-extra"><span class="pill">32,486 点</span></div></div>
    <div class="p-body" id="ptStat" style="gap:.35vh"></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">数据质量码</div>
      <div class="p-extra"><span class="pill ok">可用率 98.6%</span></div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnQuality"></div><div id="lgQuality"></div></div></div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.15">
    <div class="p-head"><div class="p-title">点位树 · 能源 / 空调</div>
      <div class="p-extra"><span class="tag" onclick="toast('点位批量导入模板已下载（演示）')">导入点位</span>
      <span class="tag" onclick="toast('点位导出 Excel（演示）')">导出</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div id="ptTree" style="flex:1;overflow:hidden;font-size:.5vw"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">异常点位</div>
      <div class="p-extra"><span class="pill bad">7 个</span><span class="pill warn">跳变 3 · 冻结 2</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="ptBadTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1.05">
    <div class="p-head"><div class="p-title">命名规范</div>
      <div class="p-extra"><span class="pill">统一模型</span></div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.85">
      <div>· 格式：<b style="color:#cfe3ff">园区.楼栋.系统.设备.测点</b></div>
      <div>· 示例：<b style="color:#9db4dd">P1.B1.ENERGY.T1.POWER</b></div>
      <div>· 量纲与单位随点位定义，禁止裸数</div>
      <div>· 质量码：好 / 坏 / 可疑 / 超时</div>
      <div>· 采集周期：电 15min，环境 5min，告警事件即时</div>
      <div>· 所有点位保留原始值与工程值两列</div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">采集配置</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">采集网关</span><span class="v">3 台 · 全部在线</span></div>
      <div class="kv"><span class="k">北向协议</span><span class="v">MQTT / HTTP</span></div>
      <div class="kv"><span class="k">断点续传</span><span class="v">本地缓存 7 天</span></div>
      <div class="kv"><span class="k">补传成功率</span><span class="v" style="color:#8cffc1">99.2%</span></div>
      <div class="kv"><span class="k">异常标记</span><span class="v">跳变 / 冻结 / 超量程</span></div>
    </div>
  </div>
</div>
"""

TPL_OPS = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">账号与角色</div>
      <div class="p-extra"><span class="pill ok">无异常账号</span></div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnAcc"></div><div id="lgAcc"></div></div></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">安全策略</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>双因子登录</span><span>管理员强制</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>会话超时</span><span>30 分钟</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>操作留痕</span><span>180 天</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>敏感操作双人复核</span><span>已启用</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>弱口令检查</span><span>2 个待整改</span></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.05">
    <div class="p-head"><div class="p-title">登录与操作日志</div>
      <div class="p-extra"><span class="pill">近 24h · 146 条</span>
      <span class="tag" onclick="toast('日志已导出（演示，带水印）')">导出日志</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="opsLogTbl"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">备份与恢复</div>
      <div class="p-extra"><span class="pill ok">最近备份 02:00</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="bakTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">服务健康</div>
      <div class="p-extra"><span class="pill ok">5 / 5 正常</span></div></div>
    <div class="p-body" id="svcList"></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">授权与容量</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">授权点数</span><span class="v">32,486 / 40,000</span></div>
      <div class="kv"><span class="k">视频路数</span><span class="v">96 / 128</span></div>
      <div class="kv"><span class="k">存储占用</span><span class="v">10.0 TB / 14 TB</span></div>
      <div class="kv"><span class="k">License 到期</span><span class="v" style="color:#ffd59a">2027-06-30</span></div>
      <div class="kv"><span class="k">近 7 日可用率</span><span class="v" style="color:#8cffc1">99.95%</span></div>
    </div>
  </div>
</div>
"""

TPL_QUOTA = r"""
<div class="col-left">
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">本月定额执行</div>
      <div class="p-extra"><span class="pill warn">超出 3.2%</span></div></div>
    <div class="p-body">
      <div style="flex:1;display:flex;min-height:0"><div class="chart-wrap" id="gQuota" style="flex:1;min-height:0"></div></div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:.3vw;margin-top:.35vh">
        <div class="kv"><span class="k">月度定额</span><span class="v">415,000 kWh</span></div>
        <div class="kv"><span class="k">实际用量</span><span class="v" style="color:#ff8a93">428,600</span></div>
      </div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">诊断规则</div></div>
    <div class="p-body" style="gap:.3vh">
      <div class="pill ok" style="justify-content:space-between"><span>夜间基载偏高</span><span>已触发 2 次</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>单位面积超阈值</span><span>已触发 1 次</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>分项占比突变</span><span>正常</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>表计读数跳变</span><span>1 处</span></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.1">
    <div class="p-head"><div class="p-title">定额 vs 实际 · 近 7 日</div>
      <div class="p-extra"><span class="pill">按日折算</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chQuota"></div>
      <div class="legend-chips" style="margin-top:.3vh"><span><i style="background:#00d4ff"></i>实际</span>
      <span><i style="background:#ffa940"></i>定额线</span></div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">分户超定额</div>
      <div class="p-extra"><span class="tag" onclick="toast('超定额提醒已推送责任单位（演示）')">推送提醒</span></div></div>
    <div class="p-body" id="quotaRank"></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">异常诊断结论</div>
      <div class="p-extra"><span class="pill bad">3 条待处理</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="diagTbl"></div></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">处置建议</div></div>
    <div class="p-body" style="gap:.32vh;font-size:.46vw;color:#8fb0d8;line-height:1.85">
      <div>· 3F 空调夜间未停机 → 校核时间表</div>
      <div>· B1 照明白天常亮 → 调整光感阈值</div>
      <div>· T3 分表跳变 → 现场校验接线</div>
      <div>· 定额按季度复核，避免一刀切</div>
    </div>
  </div>
</div>
"""

TPL_CARBON = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">碳排构成</div>
      <div class="p-extra"><span class="pill">本月 36.2 tCO₂</span></div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnCarbon"></div><div id="lgCarbon"></div></div></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">核算边界</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.85">
      <div>· 范围二：外购电力（主要）</div>
      <div>· 范围一：天然气 / 柴油发电机</div>
      <div>· 排放因子 0.5703 tCO₂/MWh（全国电网）</div>
      <div>· 绿电抵扣：本期 0 kWh</div>
      <div>· 口径变更需留痕并重算历史</div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.1">
    <div class="p-head"><div class="p-title">近 6 个月碳排与强度</div>
      <div class="p-extra"><span class="pill ok">强度 ↓ 6.8%</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chCarbon"></div>
      <div class="legend-chips" style="margin-top:.3vh"><span><i style="background:#00d4ff"></i>月度碳排 tCO₂</span>
      <span><i style="background:#00e676"></i>强度 1.32 kg/㎡（见指标卡）</span></div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">上报记录</div>
      <div class="p-extra"><span class="pill ok">季度已报 3 次</span>
      <span class="tag" onclick="toast('碳排放报告已生成（演示）')">生成报告</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="carbonTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">减排措施</div>
      <div class="p-extra"><span class="pill ok">累计 6.4 tCO₂</span></div></div>
    <div class="p-body" id="carbonRank"></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">折算与口径</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">折合植树</span><span class="v">1.4 万棵</span></div>
      <div class="kv"><span class="k">折合家庭用电</span><span class="v">46 户·年</span></div>
      <div class="kv"><span class="k">同比变化</span><span class="v" style="color:#8cffc1">↓ 4.8%</span></div>
      <div class="kv"><span class="k">数据状态</span><span class="v">模拟测算，未核证</span></div>
    </div>
  </div>
</div>
"""

TPL_LIFT_BEH = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">不文明行为</div>
      <div class="p-extra"><span class="pill bad">今日 5 起</span></div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnBeh"></div><div id="lgBeh"></div></div></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">算法状态</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>电动车进梯</span><span>2 部 · 已启用</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>长时间挡门</span><span>2 部 · 已启用</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>蹦跳/倚门</span><span>试点 1 部</span></div>
      <div class="pill" style="justify-content:space-between"><span>吸烟识别</span><span>本期未启用</span></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.15">
    <div class="p-head"><div class="p-title">轿厢画面 · 2# 客梯</div>
      <div class="p-extra"><span class="pill ok">抓拍留证</span><span class="pill">AI 实时</span></div></div>
    <div class="p-body" style="padding:.3vh 0 0">
      <div class="vbox" style="flex:1;position:relative"><div class="camwrap" data-cam="lift"></div>
        <div class="ln"><span>CAM-LIFT-02 · 2# 客梯轿厢</span><span class="on">● 实时</span></div></div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">事件记录</div>
      <div class="p-extra"><span class="tag" onclick="toast('已联动梯控：电动车进梯阻梯（演示）')">阻梯测试</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="behTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">处置与联动</div>
      <div class="p-extra"><span class="pill ok">阻梯成功率 100%</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>电动车进梯</span><span>语音劝阻 + 阻梯</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>长时间挡门</span><span>语音提醒 + 上报</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>蹦跳</span><span>仅记录</span></div>
      <div class="pill" style="justify-content:space-between"><span>人工处置</span><span>今日 2 次</span></div>
      <div style="margin-top:auto"><span class="mbtn no" style="display:block;text-align:center" onclick="toast('已推送文明乘梯提醒（演示）')">推送提醒</span></div>
    </div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">隐私与合规</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.85">
      <div>· 轿厢内仅行为识别，不存人脸</div>
      <div>· 抓拍图 90 天自动清除</div>
      <div>· 画面仅值班与安保可查看</div>
      <div>· 本期为合成演示画面</div>
    </div>
  </div>
</div>
"""

TPL_AC_OM = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">保养计划</div>
      <div class="p-extra"><span class="pill warn">2 项临期</span></div></div>
    <div class="p-body" id="acPlan"></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">备件库存</div></div>
    <div class="p-body" id="acParts"></div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.05">
    <div class="p-head"><div class="p-title">设备健康</div>
      <div class="p-extra"><span class="pill ok">综合 95.8%</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="acHealthTbl"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">故障分布 · 近 30 天</div>
      <div class="p-extra"><span class="pill">18 起</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chAcFault"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1.05">
    <div class="p-head"><div class="p-title">维修工单</div>
      <div class="p-extra"><span class="pill">3 单在办</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="acWo"></div></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">运维提示</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.85">
      <div>· 滤网每季度清洗一次，阻力 &gt; 120Pa 预警</div>
      <div>· 皮带打滑先查张紧，再查电机</div>
      <div>· 冷媒不足优先查漏，不盲目补注</div>
      <div>· 停机检修须挂牌上锁</div>
    </div>
  </div>
</div>
"""

TPL_W_DOSE = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">药剂库存</div>
      <div class="p-extra"><span class="pill warn">1 项偏少</span></div></div>
    <div class="p-body" id="doseStock"></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">加药参数</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">PAC 投加</span><span class="v">4.2 L/h</span></div>
      <div class="kv"><span class="k">次氯酸钠</span><span class="v">2.8 L/h</span></div>
      <div class="kv"><span class="k">PAM</span><span class="v">0.6 L/h</span></div>
      <div class="kv"><span class="k">控制方式</span><span class="v">按流量比例 + 余氯反馈</span></div>
      <div class="kv"><span class="k">今日药耗</span><span class="v">￥286</span></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.1">
    <div class="p-head"><div class="p-title">加药量 · 24 小时</div>
      <div class="p-extra"><span class="pill">与进水流量联动</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chDose"></div>
      <div class="legend-chips" style="margin-top:.3vh"><span><i style="background:#00d4ff"></i>PAC L/h</span>
      <span><i style="background:#00e676"></i>次氯酸钠 L/h</span></div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">耗材更换</div>
      <div class="p-extra"><span class="tag" onclick="toast('耗材更换工单已生成（演示）')">生成更换单</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="doseTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">吨水成本</div>
      <div class="p-extra"><span class="pill ok">￥0.62 / 吨</span></div></div>
    <div class="p-body" id="doseCost"></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">安全提示</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.85">
      <div>· 药剂分区存放，酸碱隔离</div>
      <div>· 配药须佩戴护目镜与手套</div>
      <div>· 余氯控制在 0.2–0.5 mg/L</div>
      <div>· 空桶回收，禁止随意丢弃</div>
    </div>
  </div>
</div>
"""

TPL_CHG_SPACE = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">占位与周转</div>
      <div class="p-extra"><span class="pill ok">周转 3.8 次/桩</span></div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="kv"><span class="k">今日占位费</span><span class="v" style="color:#8cffc1">￥96 · 8 笔</span></div>
      <div class="kv"><span class="k">超时未挪车</span><span class="v">3 次</span></div>
      <div class="kv"><span class="k">平均充满后停留</span><span class="v">42 分钟</span></div>
      <div class="kv"><span class="k">地锁联动</span><span class="v">10 台 · 全部在线</span></div>
      <div class="kv"><span class="k">预约使用</span><span class="v">12 次 · 履约 11</span></div>
    </div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">排队与预约</div>
      <div class="p-extra"><span class="pill">高峰 18:00</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill warn" style="justify-content:space-between"><span>当前排队</span><span>2 人 · 约 25 分钟</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>预约成功</span><span>11 / 12</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>爽约</span><span>1 次 · 已释放</span></div>
      <div class="pill" style="justify-content:space-between"><span>占位提醒</span><span>短信 + App 推送</span></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.1">
    <div class="p-head"><div class="p-title">地锁与桩位体验</div>
      <div class="p-extra"><span class="pill ok">10 / 10 在位</span>
      <span class="tag" onclick="toast('地锁批量降锁已模拟（演示）')">远程降锁</span></div></div>
    <div class="p-body"><div class="devcards" id="chgSpaceDeck" style="grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(2,1fr)"></div></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">周转与停留 · 24 小时</div></div>
    <div class="p-body"><div class="chart-wrap" id="chTurn"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">体验指标</div>
      <div class="p-extra"><span class="pill ok">满意度 4.7</span></div></div>
    <div class="p-body" id="chgUx"></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">规则口径</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.85">
      <div>· 充满后 30 分钟起收占位费 12 元/h</div>
      <div>· 上不封顶，2 次欠费限制使用</div>
      <div>· 预约保留 15 分钟，超时自动释放</div>
      <div>· 本期为模拟规则，不真实扣费</div>
    </div>
  </div>
</div>
"""

TPL_P_EVENT = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">设备在线</div>
      <div class="p-extra"><span class="pill ok">38 / 40 在线</span></div></div>
    <div class="p-body" id="pkDev"></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">故障摘要</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill bad" style="justify-content:space-between"><span>出口相机 #2</span><span>识别率 82%</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>B2 余位屏</span><span>离线 8 分钟</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>道闸 4 台</span><span>正常</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>车位探测器</span><span>98% 在线</span></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.05">
    <div class="p-head"><div class="p-title">设备事件记录</div>
      <div class="p-extra"><span class="pill bad">3 条待核</span>
      <span class="tag" onclick="go('parking')">车库总控 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="pkEvtTbl"></div></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">事件分布 · 近 7 日</div></div>
    <div class="p-body"><div class="chart-wrap" id="chPkEvt"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">处置闭环</div>
      <div class="p-extra"><span class="pill ok">闭环率 96%</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>自动恢复</span><span>11 次</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>现场处置</span><span>4 次</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>待备件</span><span>1 次</span></div>
      <div class="pill" style="justify-content:space-between"><span>平均恢复时长</span><span>42 分钟</span></div>
    </div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">备件与合同</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.85">
      <div>· 相机 2 台库存，道闸主板 1 块</div>
      <div>· 原厂维保至 2027-03</div>
      <div>· 关键设备双电源，断电不影响抬杆</div>
      <div>· 本期为演示数据</div>
    </div>
  </div>
</div>
"""


def _init_plat_point():
    return r"""
function initPlatPoint() {
  document.getElementById('ptStat').innerHTML = [
    ['总点位', '32,486'], ['已启用', '31,204'], ['模拟点位', '1,282']
  ].map(x => '<div class="kv"><span class="k">' + x[0] + '</span><span class="v">' + x[1] + '</span></div>').join('') +
    '<div style="margin-top:auto;display:grid;grid-template-columns:1fr 1fr;gap:.3vw">' +
    '<div class="kv"><span class="k">电</span><span class="v">18,640</span></div>' +
    '<div class="kv"><span class="k">环境</span><span class="v">6,220</span></div>' +
    '<div class="kv"><span class="k">设备状态</span><span class="v">5,486</span></div>' +
    '<div class="kv"><span class="k">告警</span><span class="v">2,140</span></div></div>';
  drawDonut('dnQuality', [['好', 96.2, '#00e676'], ['可疑', 2.4, '#ffa940'],
    ['坏', 1.1, '#ff4d5e'], ['超时', 0.3, '#5a6b8c']], { center: '98.6', unit: '% 可用' });
  document.getElementById('lgQuality').innerHTML = legendHtml([['好', 96.2, '#00e676'], ['可疑', 2.4, '#ffa940'],
    ['坏', 1.1, '#ff4d5e'], ['超时', 0.3, '#5a6b8c']]);
  const tree = [
    [0, '能效示范园 P1'],
    [1, 'B1 楼 · 能源'],
    [2, '总表 T1', '电力 · 15min · 好'],
    [2, '分表 T3', '电力 · 15min · 可疑'],
    [2, '分表 T4', '电力 · 15min · 好'],
    [1, 'B1 楼 · 空调'],
    [2, '冷源 CH-01', '状态 · 即时 · 好'],
    [2, '末端 AHU-3F-01', '温度/阀位 · 5min · 好'],
    [1, 'B1 楼 · 污水'],
    [2, '调节池液位', '液位 · 5min · 好'],
    [2, '出水 COD', '水质 · 1h · 好']
  ];
  document.getElementById('ptTree').innerHTML = tree.map(([lv, name, meta]) =>
    '<div style="display:flex;align-items:center;gap:.4vw;padding:.28vh 0;border-bottom:1px dashed rgba(148,180,255,.08);padding-left:' + (lv * 1.1) + 'vw">' +
    '<span style="color:' + (lv === 0 ? '#00d4ff' : lv === 1 ? '#eaf6ff' : '#9db4dd') + '">' +
    (lv === 0 ? '▣ ' : lv === 1 ? '▸ ' : '· ') + name + '</span>' +
    (meta ? '<span style="margin-left:auto;color:#7d93bd;font-size:.44vw">' + meta + '</span>' : '') + '</div>').join('');
  document.getElementById('ptBadTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:8%">点位</span><span class="cell" style="width:30%">名称</span>' +
    '<span class="cell" style="width:16%">异常</span><span class="cell" style="flex:1">说明</span>' +
    '<span class="cell" style="width:12%">状态</span></div><div class="tbl-body">' +
    [['#1842', 'B1.T3.POWER', '跳变', '相邻值差 3.2 倍', '待校验'],
     ['#2206', 'B1.CH01.TEMP', '冻结', '6h 未变化', '待校验'],
     ['#3318', 'B1.AHU3F01.VALVE', '超量程', '阀位 118%', '待校验'],
     ['#4012', 'B1.PUMP1.FREQ', '跳变', '2 次/日', '已核'],
     ['#4471', 'B1.CT01.TEMP', '冻结', '3h 未变化', '待校验'],
     ['#4502', 'B1.FAN2.STATUS', '超时', '连续 3 次超时', '已核']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:8%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:30%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="width:16%;color:#ffd59a">' + r[2] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[3] + '</span>' +
      '<span class="cell" style="width:12%;color:' + (r[4] === '已核' ? '#8cffc1' : '#ff8a93') + '">' + r[4] + '</span></div>').join('') + '</div>';
}
"""


def _init_plat_ops():
    return r"""
function initPlatOps() {
  drawDonut('dnAcc', [['值班岗', 42, '#00d4ff'], ['运维', 26, '#00e676'],
    ['主管', 18, '#ffa940'], ['管理员', 14, '#7c4dff']], { center: '38', unit: '个账号' });
  document.getElementById('lgAcc').innerHTML = legendHtml([['值班岗', 42, '#00d4ff'], ['运维', 26, '#00e676'],
    ['主管', 18, '#ffa940'], ['管理员', 14, '#7c4dff']]);
  document.getElementById('opsLogTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:12%">时间</span><span class="cell" style="width:18%">账号</span>' +
    '<span class="cell" style="flex:1">操作</span><span class="cell" style="width:18%">IP</span>' +
    '<span class="cell" style="width:12%">结果</span></div><div class="tbl-body">' +
    [['14:22', '韦*成', '确认告警 A-0822', '10.0.1.36', '成功'],
     ['13:48', '李*', '下发空调时间表', '10.0.1.41', '成功'],
     ['11:06', '*琳', '导出通行记录', '10.0.9.12', '成功'],
     ['09:30', '访客账号', '尝试登录 3 次', '—', '失败'],
     ['08:12', '黄*', '重置用户密码', '10.0.1.44', '成功'],
     ['07:40', '陈*', '查看告警详情 12 条', '10.0.1.38', '成功'],
     ['06:55', '系统', '夜间巡检任务', '—', '成功']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:12%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:18%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:18%;font-family:Bahnschrift;color:#8fb0d8">' + r[3] + '</span>' +
      '<span class="cell" style="width:12%;color:' + (r[4] === '成功' ? '#8cffc1' : '#ff8a93') + '">' + r[4] + '</span></div>').join('') + '</div>';
  document.getElementById('bakTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:16%">时间</span><span class="cell" style="width:22%">类型</span>' +
    '<span class="cell" style="flex:1">范围</span><span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['今日 02:00', '全量', '配置 + 数据', '成功'],
     ['昨日 02:00', '全量', '配置 + 数据', '成功'],
     ['昨日 14:00', '增量', '告警与工单', '成功'],
     ['12-12 02:00', '全量', '配置 + 数据', '成功'],
     ['12-01 02:00', '全量（月备）', '含历史归档', '成功']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:16%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:22%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:14%;color:#8cffc1">' + r[3] + '</span></div>').join('') + '</div>';
  document.getElementById('svcList').innerHTML = onlineHtml([
    ['采集网关', 100, '#00e676'], ['告警服务', 100, '#00e676'], ['工单服务', 100, '#00e676'],
    ['报表服务', 96, '#00d4ff'], ['视频接入', 94, '#ffa940']
  ]);
}
"""


def _init_energy_quota():
    return r"""
function initEnergyQuota() {
  drawGauge('gQuota', 103.2, 100, { unit: '% 定额执行', color: '#ffa940' });
  drawLine('chQuota', { labels: ['一','二','三','四','五','六','日'], max: 20,
    threshold: { value: 13.8, label: '日定额 13.8k' }, series: [
    { data: [13.2, 12.6, 14.4, 13.9, 15.2, 11.8, 10.4], color: '#00d4ff', bar: true }
  ]});
  document.getElementById('quotaRank').innerHTML = rankHtml([
    ['3F 办公区', 118, '#ff4d5e'], ['4F 办公区', 106, '#ffa940'], ['1F 商业', 101, '#ffa940'],
    ['公共照明', 96, '#00d4ff'], ['空调主机', 94, '#00d4ff'], ['B1 设备区', 88, '#00e676']
  ], '%');
  document.getElementById('diagTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:16%">对象</span><span class="cell" style="width:18%">问题</span>' +
    '<span class="cell" style="flex:1">依据</span><span class="cell" style="width:12%">级别</span></div><div class="tbl-body">' +
    [['3F 空调', '夜间未停机', '0–6 时基载 18.6kW', '重要'],
     ['B1 照明', '白天常亮', '光照 &gt; 800lux 仍运行', '一般'],
     ['T3 分表', '读数跳变', '2 次/日 差值 3.2 倍', '一般'],
     ['1F 商业', '照明超时', '闭店后 2h 未关', '一般']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:16%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:18%;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#8fb0d8">' + r[2] + '</span>' +
      '<span class="cell" style="width:12%;color:' + (r[3] === '重要' ? '#ffd59a' : '#00d4ff') + '">' + r[3] + '</span></div>').join('') + '</div>';
}
"""


def _init_energy_carbon():
    return r"""
function initEnergyCarbon() {
  drawDonut('dnCarbon', [['外购电力', 32.4, '#00d4ff'], ['天然气', 3.1, '#ffa940'],
    ['柴油', 0.7, '#ff4d5e']], { center: '36.2', unit: 'tCO₂' });
  document.getElementById('lgCarbon').innerHTML = legendHtml([['外购电力', 32.4, '#00d4ff'],
    ['天然气', 3.1, '#ffa940'], ['柴油', 0.7, '#ff4d5e']]);
  drawLine('chCarbon', { labels: ['7月','8月','9月','10月','11月','12月'], max: 40, series: [
    { data: [31.2, 34.6, 38.4, 36.8, 35.1, 36.2], color: '#00d4ff', bar: true }
  ]});
  document.getElementById('carbonTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:16%">期间</span><span class="cell" style="width:18%">碳排</span>' +
    '<span class="cell" style="flex:1">去向</span><span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['2026 Q4', '36.2 tCO₂', '集团 ESG 平台', '已提交'],
     ['2026 Q3', '38.4 tCO₂', '集团 ESG 平台', '已提交'],
     ['2026 Q2', '34.6 tCO₂', '街道碳普', '已提交'],
     ['2026 Q1', '31.2 tCO₂', '集团 ESG 平台', '已提交']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:16%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:18%;font-family:Bahnschrift;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:14%;color:#8cffc1">' + r[3] + '</span></div>').join('') + '</div>';
  document.getElementById('carbonRank').innerHTML = rankHtml([
    ['空调群控', 2.6, '#00e676'], ['照明分时', 1.8, '#00e676'], ['电梯休眠', 1.1, '#00d4ff'],
    ['充电错峰', 0.6, '#00d4ff'], ['水泵变频', 0.3, '#4fc3f7']
  ], ' tCO₂');
}
"""


def _init_lift_behavior():
    return r"""
function initLiftBehavior() {
  drawDonut('dnBeh', [['电动车进梯', 8, '#ff4d5e'], ['长时间挡门', 5, '#ffa940'],
    ['蹦跳倚门', 3, '#00d4ff'], ['其他', 2, '#5a6b8c']], { center: '18', unit: '起/周' });
  document.getElementById('lgBeh').innerHTML = legendHtml([['电动车进梯', 8, '#ff4d5e'],
    ['长时间挡门', 5, '#ffa940'], ['蹦跳倚门', 3, '#00d4ff'], ['其他', 2, '#5a6b8c']]);
  document.getElementById('behTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:10%">时间</span><span class="cell" style="width:12%">电梯</span>' +
    '<span class="cell" style="width:18%">行为</span><span class="cell" style="flex:1">处置</span>' +
    '<span class="cell" style="width:12%">状态</span></div><div class="tbl-body">' +
    [['13:42', '2# 客梯', '电动车进梯', '语音劝阻 · 阻梯', '已阻断'],
     ['11:08', '1# 货梯', '长时间挡门', '语音提醒', '已关'],
     ['09:26', '2# 客梯', '蹦跳倚门', '仅记录', '已核'],
     ['08:14', '3# 客梯', '电动车进梯', '语音劝阻 · 阻梯', '已阻断'],
     ['15:20', '1# 货梯', '长时间挡门', '语音提醒 · 门已关', '已关'],
     ['10:02', '3# 客梯', '电动车进梯', '语音劝阻 · 阻梯', '已阻断']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:10%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:12%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="width:18%;color:#ffd59a">' + r[2] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[3] + '</span>' +
      '<span class="cell" style="width:12%;color:#8cffc1">' + r[4] + '</span></div>').join('') + '</div>';
}
"""


def _init_ac_om():
    return r"""
function initAcOm() {
  document.getElementById('acPlan').innerHTML = [
    ['滤网清洗 · 全部末端', '12-18', '已排期', 'ok'],
    ['皮带检查 · AHU-4F', '12-22', '临期', 'warn'],
    ['冷媒检漏 · CH-03', '01-06', '已排期', 'ok'],
    ['冷却塔清洗 · 屋面', '01-15', '临期', 'warn']
  ].map(m => '<div style="display:flex;align-items:center;gap:.4vw;font-size:.5vw;padding:.42vh 0;border-bottom:1px dashed rgba(148,180,255,.1)">' +
    '<span style="flex:1;color:#cfe3ff">' + m[0] + '</span>' +
    '<span style="font-family:Bahnschrift;color:#8fb0d8">' + m[1] + '</span>' +
    '<span style="color:' + (m[3] === 'ok' ? '#8cffc1' : '#ffd59a') + '">' + m[2] + '</span></div>').join('');
  document.getElementById('acParts').innerHTML = onlineHtml([
    ['滤网', 86, '#00e676'], ['皮带', 62, '#ffa940'], ['轴承', 74, '#00d4ff'], ['冷媒 R134a', 58, '#ffa940']
  ]);
  document.getElementById('acHealthTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:22%">设备</span><span class="cell" style="width:16%">健康</span>' +
    '<span class="cell" style="flex:1">上次保养</span><span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['CH-01 冷水机组', '98%', '12-02', '正常'],
     ['CH-03 冷水机组', '92%', '11-28', '正常'],
     ['AHU-4F-01', '88%', '11-20', '预警'],
     ['AHU-3F-01', '96%', '12-06', '正常'],
     ['冷却塔 CT-01', '94%', '12-01', '正常']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:22%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:16%;font-family:Bahnschrift;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift;color:#8fb0d8">' + r[2] + '</span>' +
      '<span class="cell" style="width:14%;color:' + (r[3] === '正常' ? '#8cffc1' : '#ffd59a') + '">' + r[3] + '</span></div>').join('') + '</div>';
  drawLine('chAcFault', { labels: ['滤网脏堵','皮带','传感器','冷媒','其他'], max: 10, series: [
    { data: [8, 4, 3, 2, 1], color: '#00d4ff', bar: true }
  ]});
  document.getElementById('acWo').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:14%">工单</span><span class="cell" style="width:24%">设备</span>' +
    '<span class="cell" style="flex:1">问题</span><span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['WO-2201', 'AHU-4F-01', '送风温度偏高', '处理中'],
     ['WO-2202', 'CH-03', '冷媒压力偏低', '待备件'],
     ['WO-2203', 'CT-01', '风机异响', '已派单'],
     ['WO-2204', 'AHU-3F-02', '滤网压差高', '已完工']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:14%;color:#7d93bd;font-family:Bahnschrift">' + r[0] + '</span>' +
      '<span class="cell" style="width:24%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:14%;color:' + (r[3] === '待备件' ? '#ffd59a' : '#00d4ff') + '">' + r[3] + '</span></div>').join('') + '</div>';
}
"""


def _init_water_dose():
    return r"""
function initWaterDose() {
  document.getElementById('doseStock').innerHTML = onlineHtml([
    ['PAC', 72, '#00d4ff'], ['次氯酸钠', 64, '#00e676'], ['PAM', 28, '#ffa940'], ['消泡剂', 56, '#4fc3f7']
  ]);
  drawLine('chDose', { labels: ['0','4','8','12','16','20','24'], max: 8, series: [
    { data: [3.1, 2.6, 2.4, 3.8, 4.6, 5.2, 4.1], color: '#00d4ff', fill: true, width: 1.8 },
    { data: [2.0, 1.7, 1.6, 2.6, 3.1, 3.4, 2.8], color: '#00e676', width: 1.6 }
  ]});
  document.getElementById('doseTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:20%">耗材</span><span class="cell" style="width:16%">余量</span>' +
    '<span class="cell" style="flex:1">更换周期</span><span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['PAC 25kg 袋', '18 袋', '约 12 天', '正常'],
     ['次氯酸钠桶', '6 桶', '约 9 天', '正常'],
     ['PAM 25kg', '3 袋', '约 5 天', '偏少'],
     ['MBR 膜元件', '2 支', '2027-04', '库存'],
     ['加药泵软管', '4 根', '约 90 天', '库存']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:20%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:16%;font-family:Bahnschrift;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#8fb0d8">' + r[2] + '</span>' +
      '<span class="cell" style="width:14%;color:' + (r[3] === '偏少' ? '#ff8a93' : '#8cffc1') + '">' + r[3] + '</span></div>').join('') + '</div>';
  document.getElementById('doseCost').innerHTML = rankHtml([
    ['药剂费', 0.28, '#00d4ff'], ['电费', 0.22, '#00e676'], ['人工', 0.08, '#ffa940'], ['污泥处置', 0.04, '#7c4dff']
  ], ' 元');
}
"""


def _init_charger_space():
    return r"""
function initChargerSpace() {
  const st = [['C-01','空闲',0],['C-02','充电中',72],['C-03','空闲',0],['C-04','占位',0],
    ['C-05','空闲',0],['C-06','充电中',48],['C-07','预约',0],['C-08','充电中',36],
    ['C-09','空闲',0],['C-10','空闲',0]];
  document.getElementById('chgSpaceDeck').innerHTML = st.map(function (c) {
    const run = c[1] === '充电中', hold = c[1] === '占位', rev = c[1] === '预约';
    return '<div class="devc' + (hold ? ' alarm' : '') + '" onclick="toast(\'' + c[0] + ' · ' + c[1] + '（演示）\')">' +
      '<div class="hd"><span class="dot" style="background:' +
      (hold ? '#ff4d5e' : rev ? '#7c4dff' : run ? '#00e676' : '#4a5c7d') + '"></span>' +
      '<span class="nm">' + c[0] + '</span><span class="st">' + c[1] + '</span></div>' +
      '<div class="vv">' + (run ? c[2] + '<small>%</small>' : '—') + '</div>' +
      '<div class="sb">' + (hold ? '地锁抬起 · 占位中' : rev ? '预约保留 15 分钟' : run ? '充电进度' : '可预约') + '</div></div>';
  }).join('');
  drawLine('chTurn', { labels: ['0','4','8','12','16','20','24'], max: 5, series: [
    { data: [0.8, 0.6, 0.4, 1.2, 2.1, 3.8, 2.6], color: '#00d4ff', fill: true, width: 1.8 }
  ]});
  document.getElementById('chgUx').innerHTML = onlineHtml([
    ['一次成功率', 96, '#00e676'], ['平均等待', 72, '#00d4ff'], ['占位费收缴', 88, '#00e676'], ['满意度', 94, '#00d4ff']
  ]);
}
"""


def _init_parking_event():
    return r"""
function initParkingEvent() {
  document.getElementById('pkDev').innerHTML = onlineHtml([
    ['入口相机', 100, '#00e676'], ['出口相机', 75, '#ffa940'], ['道闸', 100, '#00e676'],
    ['余位屏', 50, '#ff4d5e'], ['车位探测器', 98, '#00e676']
  ]);
  document.getElementById('pkEvtTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:10%">时间</span><span class="cell" style="width:18%">设备</span>' +
    '<span class="cell" style="width:18%">事件</span><span class="cell" style="flex:1">处置</span>' +
    '<span class="cell" style="width:12%">状态</span></div><div class="tbl-body">' +
    [['13:36', '出口相机 #2', '识别率下降 82%', '擦镜头 · 复测 96%', '已恢复'],
     ['11:02', 'B2 余位屏', '通讯中断 8 分钟', '重启后恢复', '已恢复'],
     ['09:18', '入口道闸 2', '连续 2 次误抬杆', '校准地感线圈', '待复核'],
     ['08:44', 'C-05 地锁', '抬锁失败', '现场手动处理', '已恢复'],
     ['07:52', '入口相机 #1', '夜间补光异常', '更换补光灯', '已恢复']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:10%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:18%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="width:18%;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="flex:1;color:#8fb0d8">' + r[3] + '</span>' +
      '<span class="cell" style="width:12%;color:' + (r[4] === '待复核' ? '#ffd59a' : '#8cffc1') + '">' + r[4] + '</span></div>').join('') + '</div>';
  drawLine('chPkEvt', { labels: ['一','二','三','四','五','六','日'], max: 8, series: [
    { data: [3, 2, 4, 2, 3, 5, 2], color: '#ffa940', bar: true }
  ]});
}
"""


VIEW_POINT = {
    'key': 'plat-point', 'module': 'plat', 'title': '点位与数据模型', 'group': '平台',
    'kpis': [
        {'t': '点位总数', 'v': '32,486', 'u': '点', 'd': '已启用 31,204', 'ac': '#00d4ff'},
        {'t': '数据可用率', 'v': '98.6', 'u': '%', 'd': '可疑+坏 3.5%', 'ac': '#00e676'},
        {'t': '异常点位', 'v': '7', 'u': '个', 'd': '跳变 3 · 冻结 2', 'ac': '#ffa940'},
        {'t': '采集网关', 'v': '3', 'u': '台', 'd': '全部在线', 'ac': '#00d4ff'},
    ],
    'body': TPL_POINT, 'init': 'initPlatPoint',
}

VIEW_OPS = {
    'key': 'plat-ops', 'module': 'plat', 'title': '运维与安全', 'group': '平台',
    'kpis': [
        {'t': '账号数', 'v': '38', 'u': '个', 'd': '无异常账号', 'ac': '#00d4ff'},
        {'t': '今日操作', 'v': '146', 'u': '条', 'd': '失败 1 · 已拦截', 'ac': '#00d4ff'},
        {'t': '备份状态', 'v': '3/3', 'u': '', 'd': '最近 02:00', 'ac': '#00e676'},
        {'t': '平台可用率', 'v': '99.95', 'u': '%', 'd': '近 7 日', 'ac': '#00e676'},
    ],
    'body': TPL_OPS, 'init': 'initPlatOps',
}

VIEW_QUOTA = {
    'key': 'energy-quota', 'module': 'energy', 'title': '定额与诊断', 'group': '能源',
    'kpis': [
        {'t': '月度定额', 'v': '415,000', 'u': 'kWh', 'd': '按季度复核', 'ac': '#00d4ff'},
        {'t': '实际用量', 'v': '428,600', 'u': 'kWh', 'd': '超定额 3.2%', 'ac': '#ff4d5e'},
        {'t': '超定额户', 'v': '2', 'u': '户', 'd': '3F / 4F 办公', 'ac': '#ffa940'},
        {'t': '诊断异常', 'v': '3', 'u': '条', 'd': '待处理 3', 'ac': '#ffa940'},
    ],
    'body': TPL_QUOTA, 'init': 'initEnergyQuota',
}

VIEW_CARBON = {
    'key': 'energy-carbon', 'module': 'energy', 'title': '碳排与上报', 'group': '能源',
    'kpis': [
        {'t': '本月碳排', 'v': '36.2', 'u': 'tCO₂', 'd': '同比 ↓ 4.8%', 'ac': '#00d4ff'},
        {'t': '单位面积强度', 'v': '1.32', 'u': 'kg/㎡', 'd': '较去年 ↓ 6.8%', 'ac': '#00e676'},
        {'t': '减排量', 'v': '6.4', 'u': 'tCO₂', 'd': '措施累计', 'ac': '#00e676'},
        {'t': '上报', 'v': '4', 'u': '次', 'd': '季度已报 3 次', 'ac': '#00d4ff'},
    ],
    'body': TPL_CARBON, 'init': 'initEnergyCarbon',
}

VIEW_LIFT_BEH = {
    'key': 'lift-behavior', 'module': 'lift', 'title': '视频与行为', 'group': '设施',
    'kpis': [
        {'t': '行为事件', 'v': '5', 'u': '起', 'd': '本周 18 起', 'ac': '#ffa940'},
        {'t': '阻梯成功', 'v': '100', 'u': '%', 'd': '电动车进梯 8 次', 'ac': '#00e676'},
        {'t': '启用算法', 'v': '3', 'u': '类', 'd': '覆盖 5 部电梯', 'ac': '#00d4ff'},
        {'t': '人工处置', 'v': '2', 'u': '次', 'd': '平均 8 分钟', 'ac': '#00d4ff'},
    ],
    'body': TPL_LIFT_BEH, 'init': 'initLiftBehavior',
}

VIEW_AC_OM = {
    'key': 'ac-om', 'module': 'ac', 'title': '运维与耗材', 'group': '设施',
    'kpis': [
        {'t': '设备健康', 'v': '95.8', 'u': '%', 'd': '预警 1 台', 'ac': '#00d4ff'},
        {'t': '本月故障', 'v': '18', 'u': '起', 'd': '滤网脏堵 8 起', 'ac': '#ffa940'},
        {'t': '临期保养', 'v': '2', 'u': '项', 'd': '滤网 / 皮带', 'ac': '#ffa940'},
        {'t': '备件满足率', 'v': '86', 'u': '%', 'd': '冷媒偏紧', 'ac': '#00d4ff'},
    ],
    'body': TPL_AC_OM, 'init': 'initAcOm',
}

VIEW_W_DOSE = {
    'key': 'water-dose', 'module': 'water', 'title': '加药与耗材', 'group': '设施',
    'kpis': [
        {'t': '今日药耗', 'v': '286', 'u': '元', 'd': '吨水 0.28 元', 'ac': '#00d4ff'},
        {'t': '吨水成本', 'v': '0.62', 'u': '元/吨', 'd': '含电与人工', 'ac': '#00e676'},
        {'t': '余氯', 'v': '0.32', 'u': 'mg/L', 'd': '控制 0.2–0.5', 'ac': '#00e676'},
        {'t': '库存预警', 'v': '1', 'u': '项', 'd': 'PAM 约 5 天', 'ac': '#ffa940'},
    ],
    'body': TPL_W_DOSE, 'init': 'initWaterDose',
}

VIEW_CHG_SPACE = {
    'key': 'charger-space', 'module': 'charger', 'title': '占位与体验', 'group': '能源',
    'kpis': [
        {'t': '占位费', 'v': '96', 'u': '元', 'd': '8 笔 · 今日', 'ac': '#00e676'},
        {'t': '周转', 'v': '3.8', 'u': '次/桩', 'd': '日均', 'ac': '#00d4ff'},
        {'t': '预约履约', 'v': '11/12', 'u': '', 'd': '爽约 1 次', 'ac': '#00d4ff'},
        {'t': '满意度', 'v': '4.7', 'u': '分', 'd': '5 分制 · 32 条', 'ac': '#00e676'},
    ],
    'body': TPL_CHG_SPACE, 'init': 'initChargerSpace',
}

VIEW_P_EVENT = {
    'key': 'parking-event', 'module': 'parking', 'title': '设备与事件', 'group': '安全',
    'kpis': [
        {'t': '设备在线', 'v': '38/40', 'u': '', 'd': '2 台异常', 'ac': '#ffa940'},
        {'t': '今日事件', 'v': '4', 'u': '条', 'd': '已恢复 3 · 待复核 1', 'ac': '#ffa940'},
        {'t': '平均恢复', 'v': '42', 'u': '分钟', 'd': '自动恢复为主', 'ac': '#00d4ff'},
        {'t': '闭环率', 'v': '96', 'u': '%', 'd': '近 30 天', 'ac': '#00e676'},
    ],
    'body': TPL_P_EVENT, 'init': 'initParkingEvent',
}
