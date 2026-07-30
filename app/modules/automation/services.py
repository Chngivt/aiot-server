import logging
from typing import Dict, Any, Tuple
from app.extensions import db
from app.modules.automation.models import AutomationRule
from app.modules.device.services import DeviceService

class AutomationService:
    @staticmethod
    def get_all_rules():
        return AutomationRule.query.all()
        
    @staticmethod
    def create_rule(data: Dict[str, Any]) -> Tuple[bool, str]:
        try:
            rule = AutomationRule(
                name=data.get('name'),
                sensor_id=data.get('sensor_id'),
                condition=data.get('condition'),
                threshold=float(data.get('threshold')),
                action_device_id=data.get('action_device_id'),
                action_state=data.get('action_state')
            )
            db.session.add(rule)
            db.session.commit()
            return True, "Thêm luật tự động hóa thành công."
        except Exception as e:
            logging.error(f"Lỗi tạo luật: {e}")
            return False, "Lỗi hệ thống khi thêm luật."

    @staticmethod
    def toggle_rule(rule_id: int) -> Tuple[bool, str]:
        rule = db.session.get(AutomationRule, rule_id)
        if rule:
            rule.is_active = not rule.is_active
            db.session.commit()
            return True, "Cập nhật trạng thái thành công."
        return False, "Không tìm thấy luật."

    @staticmethod
    def delete_rule(rule_id: int) -> Tuple[bool, str]:
        rule = db.session.get(AutomationRule, rule_id)
        if rule:
            db.session.delete(rule)
            db.session.commit()
            return True, "Đã xóa luật tự động hóa."
        return False, "Không tìm thấy luật."

    @staticmethod
    def check_rules(sensor_id: int, current_value: float):
        # Lấy các luật đang được kích hoạt cho cảm biến này
        rules = AutomationRule.query.filter_by(sensor_id=sensor_id, is_active=True).all()
        for rule in rules:
            trigger = False
            if rule.condition == '>' and current_value > rule.threshold: trigger = True
            elif rule.condition == '<' and current_value < rule.threshold: trigger = True
            elif rule.condition == '>=' and current_value >= rule.threshold: trigger = True
            elif rule.condition == '<=' and current_value <= rule.threshold: trigger = True
            elif rule.condition == '==' and current_value == rule.threshold: trigger = True
            
            if trigger:
                logging.info(f"Automation Triggered: {rule.name} | Condition met: {current_value} {rule.condition} {rule.threshold}")
                # Gửi lệnh điều khiển thiết bị
                DeviceService.control_device(rule.action_device_id, rule.action_state)
