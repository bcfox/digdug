"""
Stock management API with online search capabilities
"""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import List
from datetime import datetime, timezone
import json
from pathlib import Path
import yfinance as yf

router = APIRouter(prefix="/stocks", tags=["stocks"])

# Database file path (same directory as .env)
DB_PATH = Path(__file__).resolve().parent.parent / 'stocks_database.json'


# Pydantic Models
class Stock(BaseModel):
    ticker: str
    company_name: str
    added: str  # ISO 8601 UTC timestamp
    lastModified: str  # ISO 8601 UTC timestamp


class StockCreate(BaseModel):
    ticker: str
    company_name: str


class StockUpdate(BaseModel):
    company_name: str


class StockSearchResult(BaseModel):
    ticker: str
    company_name: str


# Database Helper Functions
def read_database() -> dict:
    """Read the stocks database from JSON file"""
    if not DB_PATH.exists():
        return {}

    try:
        with open(DB_PATH, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}


def write_database(data: dict) -> None:
    """Write stocks database to JSON file"""
    with open(DB_PATH, 'w') as f:
        json.dump(data, f, indent=2)


def get_utc_timestamp() -> str:
    """Get current UTC timestamp in ISO 8601 format"""
    return datetime.now(timezone.utc).isoformat()


# CRUD Endpoints

@router.post("/", response_model=Stock, status_code=status.HTTP_201_CREATED)
async def create_stock(stock: StockCreate):
    """
    Create a new stock entry
    - Accepts ticker and company_name
    - Auto-generates added and lastModified timestamps
    """
    db = read_database()

    # Check if ticker already exists (case-insensitive)
    ticker_upper = stock.ticker.upper()
    if ticker_upper in db:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Stock with ticker '{ticker_upper}' already exists"
        )

    # Create stock with timestamps
    timestamp = get_utc_timestamp()
    new_stock = Stock(
        ticker=ticker_upper,
        company_name=stock.company_name,
        added=timestamp,
        lastModified=timestamp
    )

    # Save to database
    db[ticker_upper] = new_stock.model_dump()
    write_database(db)

    return new_stock


@router.get("/", response_model=List[Stock])
async def list_stocks():
    """Get a list of all stocks"""
    db = read_database()
    return [Stock(**stock_data) for stock_data in db.values()]


@router.get("/{ticker}", response_model=Stock)
async def get_stock(ticker: str):
    """Get a single stock by ticker"""
    db = read_database()
    ticker_upper = ticker.upper()

    if ticker_upper not in db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock with ticker '{ticker_upper}' not found"
        )

    return Stock(**db[ticker_upper])


@router.put("/{ticker}", response_model=Stock)
async def update_stock(ticker: str, stock_update: StockUpdate):
    """
    Update a stock's company name
    - Only company_name can be updated
    - Updates lastModified timestamp
    """
    db = read_database()
    ticker_upper = ticker.upper()

    if ticker_upper not in db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock with ticker '{ticker_upper}' not found"
        )

    # Update company name and lastModified timestamp
    stock_data = db[ticker_upper]
    stock_data['company_name'] = stock_update.company_name
    stock_data['lastModified'] = get_utc_timestamp()

    # Save to database
    write_database(db)

    return Stock(**stock_data)


@router.delete("/{ticker}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_stock(ticker: str):
    """Delete a stock by ticker"""
    db = read_database()
    ticker_upper = ticker.upper()

    if ticker_upper not in db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock with ticker '{ticker_upper}' not found"
        )

    # Delete from database
    del db[ticker_upper]
    write_database(db)

    return None


# Search Endpoints (using yfinance for online data)

@router.get("/search/ticker/{ticker}", response_model=StockSearchResult)
async def search_by_ticker(ticker: str):
    """
    Search for company name by stock ticker using online data
    Returns company name for the given ticker
    """
    try:
        stock = yf.Ticker(ticker.upper())
        info = stock.info

        # Get company name (try different fields)
        company_name = info.get('longName') or info.get('shortName') or info.get('name')

        if not company_name:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No company found for ticker '{ticker.upper()}'"
            )

        return StockSearchResult(
            ticker=ticker.upper(),
            company_name=company_name
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Error searching for ticker '{ticker.upper()}': {str(e)}"
        )


@router.get("/search/company/{partial_name}", response_model=List[StockSearchResult])
async def search_by_company_name(partial_name: str):
    """
    Search for stock tickers by partial company name using online data
    Returns a list of matching stocks

    Note: This uses yfinance's search which may have limitations.
    For production, consider using a dedicated stock search API.
    """
    try:
        # yfinance doesn't have a built-in company name search
        # We'll implement a basic search using common ticker patterns
        # For production, you'd want to use a proper stock search API

        results = []
        partial_lower = partial_name.lower()

        # Try some common tickers that might match
        # This is a simplified approach - for production use a proper search API
        common_tickers = [
            'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META', 'TSLA', 'NVDA',
            'JPM', 'V', 'WMT', 'DIS', 'NFLX', 'INTC', 'AMD', 'PYPL',
            'IBM', 'ORCL', 'CSCO', 'CRM', 'ADBE'
        ]

        for ticker_symbol in common_tickers:
            try:
                stock = yf.Ticker(ticker_symbol)
                info = stock.info
                company_name = info.get('longName') or info.get('shortName') or ''

                if partial_lower in company_name.lower():
                    results.append(StockSearchResult(
                        ticker=ticker_symbol,
                        company_name=company_name
                    ))
            except:
                continue

        return results

    except Exception as e:
        # Return empty array on error
        return []
