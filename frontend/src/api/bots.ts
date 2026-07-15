import api from "./axios";

export interface BotCreate {
    name: string;
    symbol: string;
    timeframe: string;
    strategy: string;
}

export interface BotUpdate {
    name?: string;
    symbol?: string;
    timeframe?: string;
    strategy?: string;
    enabled?: boolean;
}

export const getBots = async () =>
    (await api.get("/bots")).data;

export const getBot = async (id: number) =>
    (await api.get(`/bots/${id}`)).data;

export const createBot = async (bot: BotCreate) =>
    (await api.post("/bots", bot)).data;

export const updateBot = async (
    id: number,
    bot: BotUpdate,
) =>
    (await api.put(`/bots/${id}`, bot)).data;

export const deleteBot = async (id: number) =>
    (await api.delete(`/bots/${id}`)).data;

export const startBot = async (id: number) =>
    (await api.post(`/bots/${id}/start`)).data;

export const stopBot = async (id: number) =>
    (await api.post(`/bots/${id}/stop`)).data;

export const restartBot = async (id: number) =>
    (await api.post(`/bots/${id}/restart`)).data;

export const enableBot = async (id: number) =>
    (await api.patch(`/bots/${id}/enable`)).data;

export const disableBot = async (id: number) =>
    (await api.patch(`/bots/${id}/disable`)).data;