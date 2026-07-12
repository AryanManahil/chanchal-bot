import api from "./client";
import type { Trade } from "../types/trade";

export async function getTrades(): Promise<Trade[]> {
  const { data } = await api.get("/trades");
  return data;
}