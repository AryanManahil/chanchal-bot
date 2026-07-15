import { Modal, Form, message } from "antd";

import BotForm from "./BotForm";
import type { BotFormValues } from "./BotForm";

import {
    createBot,
    updateBot,
} from "../../api/bots";

interface Bot {
    id: number;
    name: string;
    symbol: string;
    timeframe: string;
    strategy: string;
}

interface Props {
    open: boolean;
    onClose: () => void;
    onSuccess: () => void;
    bot?: Bot | null;
}

export default function BotModal({
    open,
    onClose,
    onSuccess,
    bot,
}: Props) {
    const [form] = Form.useForm<BotFormValues>();

    const isEdit = !!bot;

    const handleOk = async () => {
        try {
            const values = await form.validateFields();

            if (isEdit && bot) {
                await updateBot(bot.id, values);

                message.success("Bot updated successfully");
            } else {
                await createBot(values);

                message.success("Bot created successfully");
            }

            form.resetFields();

            onSuccess();

            onClose();
        } catch (error) {
            console.error(error);
        }
    };

    const handleCancel = () => {
        form.resetFields();
        onClose();
    };

    return (
        <Modal
            open={open}
            destroyOnClose
            title={isEdit ? "Edit Bot" : "Create Bot"}
            okText={isEdit ? "Update" : "Create"}
            onOk={handleOk}
            onCancel={handleCancel}
        >
            <BotForm
                form={form}
                initialValues={bot ?? undefined}
            />
        </Modal>
    );
}