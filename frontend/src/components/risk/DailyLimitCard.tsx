import {
  Card,
  Form,
  InputNumber,
  Space,
  Switch,
  Divider,
} from "antd";

import {
  LineChartOutlined,
} from "@ant-design/icons";

export default function DailyLimitCard() {
  return (
    <Card
      title={
        <Space>
          <LineChartOutlined />
          Daily Limits
        </Space>
      }
    >
      <Form.Item
        label="Maximum Daily Loss (%)"
        name="max_daily_loss_percent"
      >
        <InputNumber
          min={1}
          max={100}
          step={0.5}
          style={{ width: "100%" }}
        />
      </Form.Item>

      <Form.Item
        label="Maximum Daily Profit (%)"
        name="max_daily_profit_percent"
      >
        <InputNumber
          min={1}
          max={100}
          step={0.5}
          style={{ width: "100%" }}
        />
      </Form.Item>

      <Divider />

      <Form.Item
        label="Close All Trades on Daily Loss"
        name="close_all_on_daily_loss"
        valuePropName="checked"
      >
        <Switch />
      </Form.Item>

      <Form.Item
        label="Disable Bot After Daily Loss"
        name="disable_bot_on_daily_loss"
        valuePropName="checked"
      >
        <Switch />
      </Form.Item>
    </Card>
  );
}