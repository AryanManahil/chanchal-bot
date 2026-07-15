import { Card, Form, InputNumber } from "antd";

import { ThunderboltOutlined } from "@ant-design/icons";

export default function PositionLimitCard() {
  return (
    <Card
      title={
        <>
          <ThunderboltOutlined /> Position Limits
        </>
      }
    >
      <Form.Item
        label="Maximum Trades Per Day"
        name="max_trades_per_day"
      >
        <InputNumber
          min={1}
          max={100}
          style={{ width: "100%" }}
        />
      </Form.Item>

      <Form.Item
        label="Maximum Open Positions"
        name="max_open_positions"
      >
        <InputNumber
          min={1}
          max={20}
          style={{ width: "100%" }}
        />
      </Form.Item>
    </Card>
  );
}