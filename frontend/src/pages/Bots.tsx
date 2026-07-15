import { useEffect, useState } from "react";
import { Button, Card, Space, message } from "antd";

import BotTable from "../components/bots/BotTable";
import BotModal from "../components/bots/BotModal";

import {
    getBots,
    deleteBot,
    startBot,
    stopBot,
    restartBot,
    enableBot,
    disableBot,
} from "../api/bots";

import type { Bot } from "../components/bots/BotTable";

export default function Bots() {
    const [bots, setBots] = useState<Bot[]>([]);
    const [loading, setLoading] = useState(false);

    const [modalOpen, setModalOpen] = useState(false);
    const [selectedBot, setSelectedBot] = useState<Bot | null>(null);

    const loadBots = async () => {
        try {
            setLoading(true);
            const data = await getBots();
            setBots(data);
        } catch (err: any) {
            message.error(err?.response?.data?.detail || "Failed to load bots");
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        loadBots();
    }, []);

    const handleStart = async (id: number) => {
        try {
            await startBot(id);
            message.success("Bot started");
            await loadBots();
        } catch (err: any) {
            message.error(err?.response?.data?.detail || "Failed to start bot");
        }
    };

    const handleStop = async (id: number) => {
        try {
            await stopBot(id);
            message.success("Bot stopped");
            await loadBots();
        } catch (err: any) {
            message.error(err?.response?.data?.detail || "Failed to stop bot");
        }
    };

    const handleRestart = async (id: number) => {
        try {
            await restartBot(id);
            message.success("Bot restarted");
            await loadBots();
        } catch (err: any) {
            message.error(err?.response?.data?.detail || "Failed to restart bot");
        }
    };

    const handleEnable = async (id: number) => {
        try {
            await enableBot(id);
            message.success("Bot enabled");
            await loadBots();
        } catch (err: any) {
            message.error(err?.response?.data?.detail || "Failed to enable bot");
        }
    };

    const handleDisable = async (id: number) => {
        try {
            await disableBot(id);
            message.success("Bot disabled");
            await loadBots();
        } catch (err: any) {
            message.error(err?.response?.data?.detail || "Failed to disable bot");
        }
    };

    const handleDelete = async (id: number) => {
        try {
            await deleteBot(id);
            message.success("Bot deleted");
            await loadBots();
        } catch (err: any) {
            message.error(err?.response?.data?.detail || "Failed to delete bot");
        }
    };

    return (
        <>
            <Card
                title="Bots Management"
                extra={
                    <Space>
                        <Button onClick={loadBots}>
                            Refresh
                        </Button>

                        <Button
                            type="primary"
                            onClick={() => {
                                setSelectedBot(null);
                                setModalOpen(true);
                            }}
                        >
                            New Bot
                        </Button>
                    </Space>
                }
            >
                <BotTable
                    bots={bots}
                    loading={loading}
                    onEdit={(bot) => {
                        setSelectedBot(bot);
                        setModalOpen(true);
                    }}
                    onDelete={handleDelete}
                    onStart={handleStart}
                    onStop={handleStop}
                    onRestart={handleRestart}
                    onEnable={handleEnable}
                    onDisable={handleDisable}
                />
            </Card>

            <BotModal
                open={modalOpen}
                bot={selectedBot}
                onClose={() => setModalOpen(false)}
                onSuccess={loadBots}
            />
        </>
    );
}