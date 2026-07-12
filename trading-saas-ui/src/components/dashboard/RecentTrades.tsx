import { Card, Empty, Table } from "antd";

interface Trade {
  symbol: string;
  type: string;
  lot: number;
  profit: number;
}

interface Props {
  trades: Trade[];
}

export default function RecentTrades({ trades }: Props) {
  const columns = [
    {
      title: "Symbol",
      dataIndex: "symbol",
    },
    {
      title: "Type",
      dataIndex: "type",
    },
    {
      title: "Lot",
      dataIndex: "lot",
    },
    {
      title: "Profit",
      dataIndex: "profit",
    },
  ];

  return (
    <Card title="Recent Trades">
      {trades.length === 0 ? (
        <Empty description="No Trades" />
      ) : (
        <Table
          rowKey={(r) => `${r.symbol}-${r.type}-${r.lot}`}
          columns={columns}
          dataSource={trades}
          pagination={false}
        />
      )}
    </Card>
  );
}