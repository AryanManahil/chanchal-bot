import api from "./axios";

export const getTrades = async () =>
    (await api.get("/trades")).data;

export const getTrade = async (id:number) =>
    (await api.get(`/trades/${id}`)).data;