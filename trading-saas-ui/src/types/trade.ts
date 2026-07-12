export interface Trade {
  id: number;

  symbol: string;

  side: "BUY" | "SELL";

  lot: number;

  open_price: number;

  close_price?: number;

  profit: number;

  status: "OPEN" | "CLOSED";

  open_time: string;

  close_time?: string;
}