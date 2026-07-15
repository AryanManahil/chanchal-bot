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
    DeleteOutlined,
    EditOutlined,
    PauseCircleOutlined,
    PlayCircleOutlined,
    ReloadOutlined,
    CheckCircleOutlined,
    StopOutlined,
} from "@ant-design/icons";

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
                <Tag color={getStatusColor(status)}>
                    {status.toUpperCase()}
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

            render: (_, bot) => {
                const running =
                    bot.status.toUpperCase() === "RUNNING";

                return (
                    <Space wrap>

                        <Tooltip title="Start Bot">
                            <Button
                                type="primary"
                                icon={<PlayCircleOutlined />}
                                size="small"
                                disabled={
                                    running ||
                                    !bot.enabled
                                }
                                onClick={() => onStart(bot.id)}
                            />
                        </Tooltip>

                        <Tooltip title="Stop Bot">
                            <Button
                                danger
                                icon={<PauseCircleOutlined />}
                                size="small"
                                disabled={!running}
                                onClick={() => onStop(bot.id)}
                            />
                        </Tooltip>

                        <Tooltip title="Restart Bot">
                            <Button
                                icon={<ReloadOutlined />}
                                size="small"
                                disabled={!running}
                                onClick={() => onRestart(bot.id)}
                            />
                        </Tooltip>

                        {bot.enabled ? (
                            <Tooltip title="Disable Bot">
                                <Button
                                    icon={<StopOutlined />}
                                    size="small"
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
                                    icon={<CheckCircleOutlined />}
                                    size="small"
                                    onClick={() =>
                                        onEnable(bot.id)
                                    }
                                />
                            </Tooltip>
                        )}

                        <Tooltip title="Edit Bot">
                            <Button
                                icon={<EditOutlined />}
                                size="small"
                                disabled={running}
                                onClick={() => onEdit(bot)}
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
                                    icon={<DeleteOutlined />}
                                    size="small"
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
        />
    );
}