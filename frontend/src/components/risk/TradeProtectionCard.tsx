import {
  Card,
  Divider,
  Form,
  InputNumber,
  Space,
  Switch,
} from "antd";

import {
  SafetyOutlined,
} from "@ant-design/icons";

export default function TradeProtectionCard() {
  return (
    <Card
      title={
        <Space>
          <SafetyOutlined />
          Trade Protection
        </Space>
      }
    >
      <Form.Item
        label="Stop Loss (Pips)"
        name="stop_loss_pips"
      >
        <InputNumber
          min={1}
          max={1000}
          style={{ width: "100%" }}
        />
      </Form.Item>

      <Form.Item
        label="Take Profit (Pips)"
        name="take_profit_pips"
      >
        <InputNumber
          min={1}
          max={5000}
          style={{ width: "100%" }}
        />
      </Form.Item>

      <Divider />

      <Form.Item
        label="Enable Trailing Stop"
        name="trailing_stop"
        valuePropName="checked"
      >
        <Switch />
      </Form.Item>

      <Form.Item
        label="Trailing Stop Distance"
        name="trailing_stop_pips"
      >
        <InputNumber
          min={1}
          max={500}
          style={{ width: "100%" }}
        />
      </Form.Item>

      <Divider />

      <Form.Item
        label="Enable Break Even"
        name="break_even"
        valuePropName="checked"
      >
        <Switch />
      </Form.Item>

      <Form.Item
        label="Break Even Trigger"
        name="break_even_pips"
      >
        <InputNumber
          min={1}
          max={500}
          style={{ width: "100%" }}
        />
      </Form.Item>
    </Card>
  );
}