import { Form, Input, Select } from "antd";
import type { FormInstance } from "antd";
import { useEffect } from "react";

const { Option } = Select;

export type BotFormValues = {
    name: string;
    symbol: string;
    timeframe: string;
    strategy: string;
};

interface BotFormProps {
    form: FormInstance<BotFormValues>;
    initialValues?: Partial<BotFormValues>;
}

const BotForm = ({
    form,
    initialValues,
}: BotFormProps) => {
    useEffect(() => {
        if (initialValues) {
            form.setFieldsValue(initialValues);
        } else {
            form.resetFields();
        }
    }, [form, initialValues]);

    return (
        <Form<BotFormValues>
            form={form}
            layout="vertical"
        >
            <Form.Item
                label="Bot Name"
                name="name"
                rules={[
                    {
                        required: true,
                        message: "Please enter bot name",
                    },
                ]}
            >
                <Input placeholder="Scalping Bot" />
            </Form.Item>

            <Form.Item
                label="Symbol"
                name="symbol"
                rules={[
                    {
                        required: true,
                        message: "Please select symbol",
                    },
                ]}
            >
                <Select placeholder="Select Symbol">
                    <Option value="EURUSD">EURUSD</Option>
                    <Option value="GBPUSD">GBPUSD</Option>
                    <Option value="USDJPY">USDJPY</Option>
                    <Option value="XAUUSD">XAUUSD</Option>
                    <Option value="BTCUSD">BTCUSD</Option>
                </Select>
            </Form.Item>

            <Form.Item
                label="Timeframe"
                name="timeframe"
                rules={[
                    {
                        required: true,
                        message: "Please select timeframe",
                    },
                ]}
            >
                <Select placeholder="Select Timeframe">
                    <Option value="M1">M1</Option>
                    <Option value="M5">M5</Option>
                    <Option value="M15">M15</Option>
                    <Option value="M30">M30</Option>
                    <Option value="H1">H1</Option>
                    <Option value="H4">H4</Option>
                    <Option value="D1">D1</Option>
                </Select>
            </Form.Item>

            <Form.Item
                label="Strategy"
                name="strategy"
                rules={[
                    {
                        required: true,
                        message: "Please select strategy",
                    },
                ]}
            >
                <Select placeholder="Select Strategy">
                    <Option value="EMA_RSI">
                        EMA + RSI
                    </Option>

                    <Option value="EMA_CROSS">
                        EMA Cross
                    </Option>

                    <Option value="MACD">
                        MACD
                    </Option>

                    <Option value="BOLLINGER">
                        Bollinger Bands
                    </Option>

                    <Option value="SUPPORT_RESISTANCE">
                        Support / Resistance
                    </Option>
                </Select>
            </Form.Item>
        </Form>
    );
};

export default BotForm;