-- ============================================
-- 所有数据库概览查询
-- ============================================

-- 注意：这些查询需要在对应的数据库中执行
-- 在 SQLite Viewer 中，需要先打开对应的数据库文件

-- ============================================
-- stock_analysis.db - 股票分析记录统计
-- ============================================
-- 在 stock_analysis.db 中执行：
SELECT 
    'stock_analysis' as database_name,
    COUNT(*) as total_records,
    COUNT(DISTINCT symbol) as unique_stocks
FROM analysis_records;

-- ============================================
-- stock_monitor.db - 监测股票统计
-- ============================================
-- 在 stock_monitor.db 中执行：
SELECT 
    'stock_monitor' as database_name,
    COUNT(*) as monitored_stocks,
    SUM(CASE WHEN notification_enabled = 1 THEN 1 ELSE 0 END) as notifications_enabled
FROM monitored_stocks;

-- ============================================
-- sector_strategy.db - 智策板块分析统计
-- ============================================
-- 在 sector_strategy.db 中执行：
-- SELECT COUNT(*) FROM sector_analysis;  -- 根据实际表名调整

-- ============================================
-- longhubang.db - 龙虎榜数据统计
-- ============================================
-- 在 longhubang.db 中执行：
-- SELECT COUNT(*) FROM longhubang_records;  -- 根据实际表名调整

