#!/bin/bash
# -*- coding: utf-8 -*-
#
# 招标书一键分析脚本
# 使用方法: ./tender_analysis.sh <招标书文件路径>
#

set -e  # 遇到错误立即退出

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

echo_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

echo_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 检查参数
if [ $# -lt 1 ]; then
    echo_error "请提供招标书文件路径"
    echo "使用方法: $0 <招标书文件>"
    echo "示例: $0 /path/to/tender_document.txt"
    exit 1
fi

TENDER_FILE="$1"
WORKSPACE_ROOT="/workspace"
PROJECT_NAME="tender_analysis_$(date +%Y%m%d_%H%M%S)"
PROJECT_ROOT="${WORKSPACE_ROOT}/${PROJECT_NAME}"

# 检查招标书文件是否存在
if [ ! -f "$TENDER_FILE" ]; then
    echo_error "文件不存在: $TENDER_FILE"
    exit 1
fi

echo "============================================================"
echo "             招标书智能分析系统"
echo "============================================================"
echo "招标文件: $TENDER_FILE"
echo "项目目录: $PROJECT_ROOT"
echo "开始时间: $(date '+%Y-%m-%d %H:%M:%S')"
echo "============================================================"
echo

# 步骤1: 创建项目目录
echo_info "步骤 1/6: 创建项目目录"
mkdir -p "$PROJECT_ROOT"
cd "$WORKSPACE_ROOT"

# 步骤2: 初始化GraphRAG项目
echo_info "步骤 2/6: 初始化GraphRAG项目"
python -m graphrag init --root "$PROJECT_ROOT"

if [ $? -ne 0 ]; then
    echo_error "GraphRAG初始化失败"
    exit 1
fi

# 步骤3: 复制招标书到input目录
echo_info "步骤 3/6: 准备输入文件"
cp "$TENDER_FILE" "$PROJECT_ROOT/input/tender_document.txt"

# 如果提供的是PDF,给出提示
if [[ "$TENDER_FILE" == *.pdf ]]; then
    echo_warn "检测到PDF文件,建议先转换为UTF-8编码的文本文件"
    echo_warn "可使用工具如: pdftotext, Adobe Acrobat等"
fi

# 步骤4: 复制定制配置
echo_info "步骤 4/6: 配置招标书专用设置"

# 检查配置文件是否存在
if [ -f "${WORKSPACE_ROOT}/tender_settings.yaml" ]; then
    cp "${WORKSPACE_ROOT}/tender_settings.yaml" "$PROJECT_ROOT/settings.yaml"
    echo_info "已应用招标书专用配置"
else
    echo_warn "未找到tender_settings.yaml,使用默认配置"
fi

# 复制自定义prompt(如果存在)
if [ -f "${WORKSPACE_ROOT}/prompts/extract_tender_claims.txt" ]; then
    mkdir -p "$PROJECT_ROOT/prompts"
    cp "${WORKSPACE_ROOT}/prompts/extract_tender_claims.txt" "$PROJECT_ROOT/prompts/"
    echo_info "已应用招标书专用提示词"
fi

# 步骤5: 检查API密钥
echo_info "步骤 5/6: 检查配置"

if [ ! -f "$PROJECT_ROOT/.env" ]; then
    echo_warn ".env文件不存在,正在创建..."
    echo "GRAPHRAG_API_KEY=" > "$PROJECT_ROOT/.env"
    echo_error "请在 $PROJECT_ROOT/.env 中配置GRAPHRAG_API_KEY"
    echo_error "配置完成后重新运行此脚本"
    exit 1
fi

# 检查API密钥是否已配置
if grep -q "GRAPHRAG_API_KEY=$" "$PROJECT_ROOT/.env"; then
    echo_error "请先配置API密钥到: $PROJECT_ROOT/.env"
    echo "编辑文件并设置: GRAPHRAG_API_KEY=your_api_key_here"
    exit 1
fi

# 步骤6: 执行索引构建
echo_info "步骤 6/6: 开始构建知识图谱索引"
echo_warn "此步骤可能需要较长时间,取决于招标书的大小..."
echo_warn "预计时间: 5-30分钟"
echo

python -m graphrag index --root "$PROJECT_ROOT" --verbose

if [ $? -ne 0 ]; then
    echo_error "索引构建失败"
    exit 1
fi

echo
echo "============================================================"
echo_info "索引构建完成!"
echo "============================================================"
echo

# 后续分析提示
echo "下一步操作:"
echo "1. 查看生成的知识图谱:"
echo "   ls -lh $PROJECT_ROOT/output/"
echo
echo "2. 执行标准查询套件:"
echo "   python ${WORKSPACE_ROOT}/tender_query_suite.py --root $PROJECT_ROOT --output report.xlsx"
echo
echo "3. 手动查询(示例):"
echo "   cd $PROJECT_ROOT"
echo "   python -m graphrag query --root . --method local \\"
echo "     \"列出所有投标资质要求\""
echo
echo "4. 查看图谱文件(如启用了graphml导出):"
echo "   ls $PROJECT_ROOT/output/*/artifacts/*.graphml"
echo
echo "============================================================"
echo "项目目录: $PROJECT_ROOT"
echo "完成时间: $(date '+%Y-%m-%d %H:%M:%S')"
echo "============================================================"

exit 0
