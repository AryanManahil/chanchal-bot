// src/types/risk.ts


export type RiskMode =
  | "DYNAMIC"
  | "FIXED";



export interface RiskSettings {

  id?: number;


  enabled: boolean;


  risk_mode: RiskMode;


  risk_percent: number;


  fixed_lot: number | null;


  min_lot: number;

  max_lot: number;



  stop_loss_pips: number;

  take_profit_pips: number;


  risk_reward_ratio: number;



  trailing_stop: boolean;

  trailing_stop_pips: number;



  break_even: boolean;

  break_even_pips: number;



  max_daily_loss_percent: number;

  max_daily_profit_percent: number;

  max_drawdown_percent: number;



  max_trades_per_day: number;

  max_open_positions: number;



  cooldown_seconds: number;



  allow_buy: boolean;

  allow_sell: boolean;

  allow_news_trading: boolean;



  trading_session: string;



  close_all_on_daily_loss: boolean;

  disable_bot_on_daily_loss: boolean;

  close_all_on_disconnect: boolean;



  created_at?: string;

  updated_at?: string;

}



export type RiskUpdate =
  Partial<RiskSettings>;