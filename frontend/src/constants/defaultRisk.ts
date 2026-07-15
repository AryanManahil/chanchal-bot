import type {
 RiskSettings
} from "../types/risk";


export const defaultRiskSettings:RiskSettings = {

enabled:true,

risk_mode:"DYNAMIC",

risk_percent:1,

fixed_lot:null,

min_lot:0.01,

max_lot:5,


stop_loss_pips:30,

take_profit_pips:60,

risk_reward_ratio:2,


trailing_stop:false,

trailing_stop_pips:15,


break_even:false,

break_even_pips:10,


max_daily_loss_percent:3,

max_daily_profit_percent:10,

max_drawdown_percent:15,


max_trades_per_day:5,

max_open_positions:1,


cooldown_seconds:300,


allow_buy:true,

allow_sell:true,

allow_news_trading:false,


trading_session:"ALL",


close_all_on_daily_loss:true,

disable_bot_on_daily_loss:true,

close_all_on_disconnect:true,

};