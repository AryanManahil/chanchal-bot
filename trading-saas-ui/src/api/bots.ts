import axios from "axios";

const API_URL = "http://127.0.0.1:8000";

const authHeaders = () => ({
    Authorization: `Bearer ${localStorage.getItem("token")}`,
});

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

export const getBots = async () => {
    const { data } = await axios.get(
        `${API_URL}/bots`,
        {
            headers: authHeaders(),
        },
    );

    return data;
};

export const getBot = async (id: number) => {
    const { data } = await axios.get(
        `${API_URL}/bots/${id}`,
        {
            headers: authHeaders(),
        },
    );

    return data;
};

export const createBot = async (
    bot: BotCreate,
) => {
    const { data } = await axios.post(
        `${API_URL}/bots`,
        bot,
        {
            headers: authHeaders(),
        },
    );

    return data;
};

export const updateBot = async (
    id: number,
    bot: BotUpdate,
) => {
    const { data } = await axios.put(
        `${API_URL}/bots/${id}`,
        bot,
        {
            headers: authHeaders(),
        },
    );

    return data;
};

export const deleteBot = async (
    id: number,
) => {
    const { data } = await axios.delete(
        `${API_URL}/bots/${id}`,
        {
            headers: authHeaders(),
        },
    );

    return data;
};

export const startBot = async (
    id: number,
) => {
    const { data } = await axios.post(
        `${API_URL}/bots/${id}/start`,
        {},
        {
            headers: authHeaders(),
        },
    );

    return data;
};

export const stopBot = async (
    id: number,
) => {
    const { data } = await axios.post(
        `${API_URL}/bots/${id}/stop`,
        {},
        {
            headers: authHeaders(),
        },
    );

    return data;
};

export const restartBot = async (
    id: number,
) => {
    const { data } = await axios.post(
        `${API_URL}/bots/${id}/restart`,
        {},
        {
            headers: authHeaders(),
        },
    );

    return data;
};

export const enableBot = async (
    id: number,
) => {
    const { data } = await axios.patch(
        `${API_URL}/bots/${id}/enable`,
        {},
        {
            headers: authHeaders(),
        },
    );

    return data;
};

export const disableBot = async (
    id: number,
) => {
    const { data } = await axios.patch(
        `${API_URL}/bots/${id}/disable`,
        {},
        {
            headers: authHeaders(),
        },
    );

    return data;
};