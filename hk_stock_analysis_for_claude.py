# -*- coding: utf-8 -*-
import akshare as ak
import pandas as pd
from anthropic import Anthropic
import os
from dotenv import load_dotenv

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def get_hk_fundamental(symbol: str = "00700.HK") -> dict:
    code = symbol.replace(".HK", "")
    info = ak.stock_hk_profile(symbol=code)
    trade = ak.stock_hk_spot(symbol=code)
    return {
        "标的": symbol,
        "名称": info.get("名称", ""),
        "最新价": trade.get("最新价", 0),
        "市盈率TTM": info.get("市盈率TTM", 0),
        "市净率": info.get("市净率", 0),
        "港股通标的": info.get("港股通标的", "否"),
    }

def analyze_stock_with_claude(symbol: str):
    data = get_hk_fundamental(symbol)
    prompt = f"""
你是专业港股分析师，分析以下股票：
{data}

请输出：
1 简要分析
2 投资观点（看多/观望/看空）
3 风险提示

务必标注：本分析仅供参考，不构成投资建议
"""
    response = client.messages.create(
        model="claude-3-5-sonnet-20240620",
        max_tokens=1024,
        temperature=0.3,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text