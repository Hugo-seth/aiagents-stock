-- ============================================
-- 实时监测数据库 (stock_monitor.db) 常用查询
-- ============================================

-- 1. 查看所有监测股票
SELECT 
    id,
    symbol,
    name,
    rating,
    current_price,
    json_extract(entry_range, '$.min') as entry_min,
    json_extract(entry_range, '$.max') as entry_max,
    take_profit,
    stop_loss,
    last_checked,
    notification_enabled,
    trading_hours_only
FROM monitored_stocks
ORDER BY created_at DESC;

-- 2. 查看启用通知的监测股票
SELECT 
    symbol,
    name,
    rating,
    current_price,
    notification_enabled
FROM monitored_stocks
WHERE notification_enabled = 1
ORDER BY symbol;

-- 3. 查看价格历史记录（最近50条）
SELECT 
    ph.id,
    ms.symbol,
    ms.name,
    ph.price,
    ph.timestamp
FROM price_history ph
JOIN monitored_stocks ms ON ph.stock_id = ms.id
ORDER BY ph.timestamp DESC
LIMIT 50;

-- 4. 查看通知记录
SELECT 
    n.id,
    ms.symbol,
    ms.name,
    n.type,
    n.message,
    n.triggered_at,
    n.sent
FROM notifications n
JOIN monitored_stocks ms ON n.stock_id = ms.id
ORDER BY n.triggered_at DESC;

-- 5. 统计每个监测股票的价格检查次数
SELECT 
    ms.symbol,
    ms.name,
    COUNT(ph.id) as check_count,
    MAX(ph.timestamp) as last_check
FROM monitored_stocks ms
LEFT JOIN price_history ph ON ms.id = ph.stock_id
GROUP BY ms.id, ms.symbol, ms.name
ORDER BY check_count DESC;

