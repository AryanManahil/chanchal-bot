import { useEffect, useState } from "react";
import {
  Card,
  Table,
  Tag,
  Typography,
  Space,
  Button,
  Select,
} from "antd";
import { ReloadOutlined } from "@ant-design/icons";

import { getTrades } from "../api/trades";
import type { Trade } from "../types/trade";

const { Title } = Typography;

export default function Trades() {
  const [loading, setLoading] = useState(false);
  const [trades, setTrades] = useState<Trade[]>([]);
  const [statusFilter, setStatusFilter] = useState<string>("ALL");

  const loadTrades = async () => {
    setLoading(true);

    try {
      const data = await getTrades();
      setTrades(data);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadTrades();
  }, []);

  const filteredTrades =
    statusFilter === "ALL"
      ? trades
      : trades.filter((t) => t.status === statusFilter);

  return (
    <>
      <Title level={2}>Trades</Title>

      <Card
        extra={
          <Space>
            <Select
              value={statusFilter}
              style={{ width: 140 }}
              onChange={setStatusFilter}
              options={[
                { value: "ALL", label: "All" },
                { value: "OPEN", label: "Open" },
                { value: "CLOSED", label: "Closed" },
              ]}
            />

            <Button
              icon={<ReloadOutlined />}
              onClick={loadTrades}
            >
              Refresh
            </Button>
          </Space>
        }
      >
        <Table
          loading={loading}
          rowKey="id"
          dataSource={filteredTrades}
          pagination={{ pageSize: 10 }}
          columns={[
            {
              title: "ID",
              dataIndex: "id",
            },
            {
              title: "Symbol",
              dataIndex: "symbol",
            },
            {
              title: "Side",
              dataIndex: "side",
              render: (side: string) => (
                <Tag color={side === "BUY" ? "green" : "red"}>
                  {side}
                </Tag>
              ),
            },
            {
              title: "Lot",
              dataIndex: "lot",
            },
            {
              title: "Open Price",
              dataIndex: "open_price",
            },
            {
              title: "Close Price",
              dataIndex: "close_price",
              render: (value) => value ?? "-",
            },
            {
              title: "Profit",
              dataIndex: "profit",
              render: (profit: number) => (
                <span
                  style={{
                    color: profit >= 0 ? "green" : "red",
                    fontWeight: 600,
                  }}
                >
                  {profit.toFixed(2)}
                </span>
              ),
            },
            {
              title: "Status",
              dataIndex: "status",
              render: (status: string) => (
                <Tag color={status === "OPEN" ? "blue" : "default"}>
                  {status}
                </Tag>
              ),
            },
            {
              title: "Opened",
              dataIndex: "open_time",
            },
            {
              title: "Closed",
              dataIndex: "close_time",
              render: (value) => value ?? "-",
            },
          ]}
        />
      </Card>
    </>
  );
}