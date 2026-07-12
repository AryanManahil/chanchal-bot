import { Card, Col, Row, Statistic } from "antd";

export interface AccountInfo {
  balance: number;
  equity: number;
  profit: number;
  free_margin: number;
}

interface Props {
  account: AccountInfo;
}

export default function AccountCards({ account }: Props) {
  return (
    <Row gutter={[16, 16]}>
      <Col xs={24} sm={12} lg={6}>
        <Card>
          <Statistic
            title="Balance"
            value={account.balance}
            precision={2}
          />
        </Card>
      </Col>

      <Col xs={24} sm={12} lg={6}>
        <Card>
          <Statistic
            title="Equity"
            value={account.equity}
            precision={2}
          />
        </Card>
      </Col>

      <Col xs={24} sm={12} lg={6}>
        <Card>
          <Statistic
            title="Profit"
            value={account.profit}
            precision={2}
            valueStyle={{
              color: account.profit >= 0 ? "#3f8600" : "#cf1322",
            }}
          />
        </Card>
      </Col>

      <Col xs={24} sm={12} lg={6}>
        <Card>
          <Statistic
            title="Free Margin"
            value={account.free_margin}
            precision={2}
          />
        </Card>
      </Col>
    </Row>
  );
}