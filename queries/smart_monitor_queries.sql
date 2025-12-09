-- ============================================
-- AI盯盘数据库 (smart_monitor.db) 常用查询
-- ============================================

-- 1. 查看所有盯盘任务
SELECT * FROM smart_monitor_tasks
ORDER BY created_at DESC;

-- 2. 查看活跃的盯盘任务
SELECT * FROM smart_monitor_tasks
WHERE status = 'running'
ORDER BY created_at DESC;

-- 3. 查看决策历史
SELECT * FROM ai_decisions
ORDER BY decision_time DESC
LIMIT 50;

-- 4. 查看持仓记录
SELECT * FROM positions
ORDER BY created_at DESC;

