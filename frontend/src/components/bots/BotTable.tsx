import {
    Button,
    Popconfirm,
    Space,
    Table,
    Tag,
    Tooltip,
} from "antd";

import type { ColumnsType } from "antd/es/table";

import {
    CheckCircleOutlined,
    DeleteOutlined,
    EditOutlined,
    PauseCircleOutlined,
    PlayCircleOutlined,
    ReloadOutlined,
    StopOutlined,
} from "@ant-design/icons";

export interface Bot {
    id: number;

    name: string;

    symbol: string;

    timeframe: string;

    indicators: string[];

    confirmation_required: number;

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
    const getStatusColor = (status: string) => {
        switch (status.toUpperCase()) {
            case "RUNNING":
                return "green";

            case "STOPPED":
                return "red";

            case "PAUSED":
                return "orange";

            case "ERROR":
                return "volcano";

            default:
                return "default";
        }
    };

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
            title: "TF",
            dataIndex: "timeframe",
            width: 80,
        },

        {
            title: "Indicators",

            dataIndex: "indicators",

            render: (items: string[]) => (
                <Space wrap>
                    {items?.map((item) => (
                        <Tag
                            key={item}
                            color="blue"
                        >
                            {item}
                        </Tag>
                    ))}
                </Space>
            ),
        },

        {
            title: "Confirm",

            dataIndex: "confirmation_required",

            width: 90,

            render: (value: number) => (
                <Tag color="purple">
                    {value}
                </Tag>
            ),
        },

        {
            title: "Status",

            dataIndex: "status",

            width: 100,

            render: (status: string) => (
                <Tag color={getStatusColor(status)}>
                    {status.toUpperCase()}
                </Tag>
            ),
        },

        {
            title: "Enabled",

            dataIndex: "enabled",

            width: 90,

            render: (enabled: boolean) => (
                <Tag color={enabled ? "blue" : "default"}>
                    {enabled ? "YES" : "NO"}
                </Tag>
            ),
        },

        {
            title: "Actions",

            width: 260,

            render: (_, bot) => {
                const running =
                    bot.status.toUpperCase() ===
                    "RUNNING";

                return (
                    <Space wrap>

                        <Tooltip title="Start Bot">
                            <Button
                                type="primary"
                                size="small"
                                icon={<PlayCircleOutlined />}
                                disabled={
                                    running ||
                                    !bot.enabled
                                }
                                onClick={() =>
                                    onStart(bot.id)
                                }
                            />
                        </Tooltip>

                        <Tooltip title="Stop Bot">
                            <Button
                                danger
                                size="small"
                                icon={<PauseCircleOutlined />}
                                disabled={!running}
                                onClick={() =>
                                    onStop(bot.id)
                                }
                            />
                        </Tooltip>

                        <Tooltip title="Restart Bot">
                            <Button
                                size="small"
                                icon={<ReloadOutlined />}
                                disabled={!running}
                                onClick={() =>
                                    onRestart(bot.id)
                                }
                            />
                        </Tooltip>

                        {bot.enabled ? (
                            <Tooltip title="Disable Bot">
                                <Button
                                    size="small"
                                    icon={<StopOutlined />}
                                    disabled={running}
                                    onClick={() =>
                                        onDisable(bot.id)
                                    }
                                />
                            </Tooltip>
                        ) : (
                            <Tooltip title="Enable Bot">
                                <Button
                                    type="primary"
                                    size="small"
                                    icon={
                                        <CheckCircleOutlined />
                                    }
                                    onClick={() =>
                                        onEnable(bot.id)
                                    }
                                />
                            </Tooltip>
                        )}

                        <Tooltip title="Edit Bot">
                            <Button
                                size="small"
                                icon={<EditOutlined />}
                                disabled={running}
                                onClick={() =>
                                    onEdit(bot)
                                }
                            />
                        </Tooltip>

                        <Popconfirm
                            title="Delete Bot?"
                            description="This action cannot be undone."
                            okText="Delete"
                            cancelText="Cancel"
                            onConfirm={() =>
                                onDelete(bot.id)
                            }
                        >
                            <Tooltip title="Delete Bot">
                                <Button
                                    danger
                                    size="small"
                                    icon={<DeleteOutlined />}
                                    disabled={running}
                                />
                            </Tooltip>
                        </Popconfirm>

                    </Space>
                );
            },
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
            scroll={{
                x: 1100,
            }}
        />
    );
}