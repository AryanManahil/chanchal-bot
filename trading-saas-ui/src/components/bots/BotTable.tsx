import {
    Button,
    Popconfirm,
    Space,
    Table,
    Tag,
    Tooltip,
} from "antd";

import type { ColumnsType } from "antd/es/table";

export interface Bot {
    id: number;
    name: string;
    symbol: string;
    timeframe: string;
    strategy: string;
    status: string;
    enabled: boolean;
}

interface Props {
    bots: Bot[];
    loading: boolean;

    onEdit: (bot: Bot) => void;
    onDelete: (id: number) => void;

    onStart: (id: number) => void;
    onStop: (id: number) => void;
    onRestart: (id: number) => void;

    onEnable: (id: number) => void;
    onDisable: (id: number) => void;
}

export default function BotTable({
    bots,
    loading,

    onEdit,
    onDelete,

    onStart,
    onStop,
    onRestart,

    onEnable,
    onDisable,
}: Props) {
    const columns: ColumnsType<Bot> = [
        {
            title: "Bot",
            dataIndex: "name",
        },
        {
            title: "Symbol",
            dataIndex: "symbol",
        },
        {
            title: "Timeframe",
            dataIndex: "timeframe",
        },
        {
            title: "Strategy",
            dataIndex: "strategy",
        },
        {
            title: "Status",
            dataIndex: "status",
            render: (status: string) => (
                <Tag
                    color={
                        status.toUpperCase() === "RUNNING"
                            ? "green"
                            : "red"
                    }
                >
                    {status}
                </Tag>
            ),
        },
        {
            title: "Enabled",
            dataIndex: "enabled",
            render: (enabled: boolean) => (
                <Tag color={enabled ? "blue" : "default"}>
                    {enabled ? "YES" : "NO"}
                </Tag>
            ),
        },
        {
            title: "Actions",
            key: "actions",
            render: (_, bot) => (
                <Space wrap>

                    <Tooltip title="Start">
                        <Button
                            type="primary"
                            size="small"
                            onClick={() => onStart(bot.id)}
                        >
                            Start
                        </Button>
                    </Tooltip>

                    <Tooltip title="Stop">
                        <Button
                            danger
                            size="small"
                            onClick={() => onStop(bot.id)}
                        >
                            Stop
                        </Button>
                    </Tooltip>

                    <Tooltip title="Restart">
                        <Button
                            size="small"
                            onClick={() => onRestart(bot.id)}
                        >
                            Restart
                        </Button>
                    </Tooltip>

                    {bot.enabled ? (
                        <Button
                            size="small"
                            onClick={() => onDisable(bot.id)}
                        >
                            Disable
                        </Button>
                    ) : (
                        <Button
                            type="primary"
                            size="small"
                            onClick={() => onEnable(bot.id)}
                        >
                            Enable
                        </Button>
                    )}

                    <Button
                        size="small"
                        onClick={() => onEdit(bot)}
                    >
                        Edit
                    </Button>

                    <Popconfirm
                        title="Delete Bot?"
                        description="This action cannot be undone."
                        okText="Delete"
                        cancelText="Cancel"
                        onConfirm={() => onDelete(bot.id)}
                    >
                        <Button
                            danger
                            size="small"
                        >
                            Delete
                        </Button>
                    </Popconfirm>

                </Space>
            ),
        },
    ];

    return (
        <Table<Bot>
            rowKey="id"
            loading={loading}
            columns={columns}
            dataSource={bots}
            pagination={{
                pageSize: 10,
                showSizeChanger: false,
            }}
        />
    );
}