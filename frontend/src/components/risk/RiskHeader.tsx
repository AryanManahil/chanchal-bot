import { Button, Col, Row, Space, Typography } from "antd";
import {
  ReloadOutlined,
  SaveOutlined,
} from "@ant-design/icons";

const { Title, Text } = Typography;

interface Props {
  loading: boolean;
  onReset: () => void;
}

export default function RiskHeader({
  loading,
  onReset,
}: Props) {
  return (
    <Row
      justify="space-between"
      align="middle"
      style={{ marginBottom: 24 }}
    >
      <Col>
        <Title
          level={2}
          style={{ marginBottom: 4 }}
        >
          Risk Management
        </Title>

        <Text type="secondary">
          Configure your default trading risk profile.
          These settings are automatically applied to every
          trading bot unless overridden in future versions.
        </Text>
      </Col>

      <Col>
        <Space>
          <Button
            icon={<ReloadOutlined />}
            onClick={onReset}
          >
            Reset
          </Button>

          <Button
            type="primary"
            htmlType="submit"
            icon={<SaveOutlined />}
            loading={loading}
          >
            Save Settings
          </Button>
        </Space>
      </Col>
    </Row>
  );
}