import { Card, Col, Row, Statistic } from "antd";

type TradeCardsProps = {
  trades: {
    total: number;
    open: number;
    closed: number;
    profit: number;
    win_rate: number;
  };
};

export default function TradeCards({ trades }: TradeCardsProps) {
  return (
    <Card title="Trade Overview" bordered={false}>
      <Row gutter={[16, 16]}>
        <Col span={12}>
          <Statistic
            title="Total Trades"
            value={trades.total}
          />
        </Col>

        <Col span={12}>
          <Statistic
            title="Open Trades"
            value={trades.open}
          />
        </Col>

        <Col span={12}>
          <Statistic
            title="Closed Trades"
            value={trades.closed}
          />
        </Col>

        <Col span={12}>
          <Statistic
            title="Win Rate"
            value={trades.win_rate}
            suffix="%"
            precision={2}
          />
        </Col>

        <Col span={24}>
          <Statistic
            title="Profit"
            value={trades.profit}
            precision={2}
            valueStyle={{
              color: trades.profit >= 0 ? "#3f8600" : "#cf1322",
            }}
          />
        </Col>
      </Row>
    </Card>
  );
}