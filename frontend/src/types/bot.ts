export interface Bot {
  id: number;
  user_id: number;

  name: string;
  symbol: string;
  timeframe: string;
  strategy: string;

  status: string;
  enabled: boolean;
}