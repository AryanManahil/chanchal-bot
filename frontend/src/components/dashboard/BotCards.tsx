import { Card, Col, Row, Statistic } from "antd";

interface Props {
  total: number;
  running: number;
  stopped: number;
}

export default function BotStatus({
  total,
  running,
  stopped,
}: Props) {
  return (
    <Row gutter={[16, 16]}>
      <Col xs={24} md={8}>
        <Card>
          <Statistic title="Total Bots" value={total} />
        </Card>
      </Col>

      <Col xs={24} md={8}>
        <Card>
          <Statistic
            title="Running Bots"
            value={running}
            valueStyle={{ color: "#3f8600" }}
          />
        </Card>
      </Col>

      <Col xs={24} md={8}>
        <Card>
          <Statistic
            title="Stopped Bots"
            value={stopped}
            valueStyle={{ color: "#cf1322" }}
          />
        </Card>
      </Col>
    </Row>
  );
}