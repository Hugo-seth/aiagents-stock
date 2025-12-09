# SQL 查询文件使用指南

这个文件夹包含了项目各个数据库的常用 SQL 查询语句，方便使用 SQLite Viewer 插件查看数据。

## 📁 文件说明

- `stock_analysis_queries.sql` - 股票分析数据库查询
- `stock_monitor_queries.sql` - 实时监测数据库查询
- `smart_monitor_queries.sql` - AI盯盘数据库查询
- `all_databases_overview.sql` - 所有数据库概览查询

## 🚀 使用方法

### 方法一：在 SQLite Viewer 中执行

1. **打开数据库文件**
   - 在 VS Code 中右键点击 `.db` 文件
   - 选择 "Open Database" 或 "Open with SQLite Viewer"

2. **打开查询文件**
   - 打开对应的 `.sql` 文件（如 `stock_analysis_queries.sql`）
   - 选择要执行的 SQL 语句

3. **执行查询**
   - 在 SQLite Viewer 面板中找到查询编辑器
   - 或者使用命令面板：`Cmd+Shift+P` → "SQLite: Run Query"
   - 粘贴 SQL 语句并执行

### 方法二：直接在查询编辑器中编写

1. 打开数据库后，在 SQLite Viewer 面板中找到查询编辑器
2. 复制 `.sql` 文件中的查询语句
3. 粘贴到查询编辑器并执行

## 📊 数据库文件位置

- `stock_analysis.db` - 股票分析历史记录
- `stock_monitor.db` - 实时监测数据
- `smart_monitor.db` - AI盯盘数据
- `sector_strategy.db` - 智策板块分析数据
- `portfolio_stocks.db` - 持仓分析数据
- `main_force_batch.db` - 主力选股批量分析数据
- `longhubang.db` - 智瞰龙虎榜数据

## 💡 提示

- 修改查询中的股票代码、日期等参数以适应你的需求
- 使用 `LIMIT` 限制返回的记录数，避免查询大量数据
- 复杂查询可能需要一些时间，请耐心等待

## 🔍 常用查询示例

### 查看最近的10条分析记录
```sql
SELECT * FROM analysis_records 
ORDER BY created_at DESC 
LIMIT 10;
```

### 查看所有监测股票
```sql
SELECT symbol, name, rating, current_price 
FROM monitored_stocks;
```

### 统计数据库记录数
```sql
SELECT COUNT(*) FROM table_name;
```

