// src/api/risks.ts

import api from "./axios";

import type {
  RiskSettings,
  RiskUpdate,
} from "../types/risk";


class RiskApi {


  private readonly endpoint = "/risks";


  // GET /risks/me
  async get(): Promise<RiskSettings> {

    const { data } =
      await api.get<RiskSettings>(
        `${this.endpoint}/me`
      );

    return data;
  }



  // PUT /risks/me
  async update(
    values: RiskUpdate
  ): Promise<RiskSettings> {

    const { data } =
      await api.put<RiskSettings>(
        `${this.endpoint}/me`,
        values
      );

    return data;
  }



  // POST /risks/calculate-lot
  async calculateLot(
    balance:number,
    riskPercent:number,
    stopLossPips:number
  ) {

    const { data } =
      await api.post(
        `${this.endpoint}/calculate-lot`,
        null,
        {
          params:{
            balance,
            risk_percent:riskPercent,
            stop_loss_pips:stopLossPips,
          }
        }
      );

    return data;
  }



  // POST /risks/validate
  async validate(
    signal:string,
    symbol:string
  ) {

    const { data } =
      await api.post(
        `${this.endpoint}/validate`,
        null,
        {
          params:{
            signal,
            symbol,
          }
        }
      );

    return data;
  }

}


export default new RiskApi();