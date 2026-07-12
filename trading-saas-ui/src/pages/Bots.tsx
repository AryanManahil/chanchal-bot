import { useEffect, useState } from "react";
import {
    Button,
    Card,
    Space,
} from "antd";

import BotTable from "../components/bots/BotTable";
import BotModal from "../components/bots/BotModal";

import { getBots } from "../api/bots";

export default function Bots() {
    const [bots, setBots] = useState([]);

    const [loading, setLoading] =
        useState(false);

    const [modalOpen, setModalOpen] =
        useState(false);

    const [selectedBot, setSelectedBot] =
        useState<any>(null);

    const loadBots = async () => {
        try {
            setLoading(true);

            const data = await getBots();

            setBots(data);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        loadBots();
    }, []);

    return (
        <>
            <Card
                title="Bots Management"
                extra={
                    <Space>
                        <Button
                            onClick={loadBots}
                        >
                            Refresh
                        </Button>

                        <Button
                            type="primary"
                            onClick={() => {
                                setSelectedBot(
                                    null
                                );

                                setModalOpen(
                                    true
                                );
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
                    reload={loadBots}
                    onEdit={(bot) => {
                        setSelectedBot(bot);

                        setModalOpen(true);
                    }}
                />
            </Card>

            <BotModal
                open={modalOpen}
                bot={selectedBot}
                onClose={() =>
                    setModalOpen(false)
                }
                onSuccess={loadBots}
            />
        </>
    );
}