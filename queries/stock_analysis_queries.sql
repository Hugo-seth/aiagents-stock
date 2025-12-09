-- ============================================
-- 股票分析数据库 (stock_analysis.db) 常用查询
-- ============================================

-- 1. 查看所有分析记录（最近10条）
SELECT 
    id,
    symbol,
    stock_name,
    analysis_date,
    period,
    created_at
FROM analysis_records
ORDER BY created_at DESC
LIMIT 10;

-- 2. 统计每个股票的分析次数
SELECT 
    symbol,
    stock_name,
    COUNT(*) as analysis_count,
    MAX(analysis_date) as last_analysis
FROM analysis_records
GROUP BY symbol, stock_name
ORDER BY analysis_count DESC;

-- 3. 查看指定股票的所有分析记录
-- 替换 '000001' 为你要查询的股票代码
SELECT 
    id,
    symbol,
    stock_name,
    analysis_date,
    period,
    created_at
FROM analysis_records
WHERE symbol = '000001'
ORDER BY created_at DESC;

-- 4. 查看最近一周的分析记录
SELECT 
    id,
    symbol,
    stock_name,
    analysis_date,
    period
FROM analysis_records
WHERE datetime(created_at) >= datetime('now', '-7 days')
ORDER BY created_at DESC;

-- 5. 统计总记录数和唯一股票数
SELECT 
    COUNT(*) as total_records,
    COUNT(DISTINCT symbol) as unique_stocks,
    MIN(analysis_date) as first_analysis,
    MAX(analysis_date) as last_analysis
FROM analysis_records;

