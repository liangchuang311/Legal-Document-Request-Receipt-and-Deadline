from datetime import datetime, timedelta
import random

from src.db.database import SessionLocal, engine, Base
from src.models.models import (
    User, Batch, DocumentRequest, Deadline, MaterialList,
    BusinessBackground, LegalOpinion, SupplementTask, TransferRecord,
    ArchiveDirectory, StatusEnum, SourceChannelEnum, RiskLevelEnum
)


def reset_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def seed_users(db):
    users = [
        {"name": "张三", "email": "zhangsan@company.com", "role": "法务助理"},
        {"name": "李四", "email": "lisi@company.com", "role": "业务申请人"},
        {"name": "王五", "email": "wangwu@company.com", "role": "合同管理员"},
        {"name": "赵六", "email": "zhaoliu@company.com", "role": "法务经理"},
        {"name": "钱七", "email": "qianqi@company.com", "role": "业务总监"},
        {"name": "孙八", "email": "sunba@company.com", "role": "档案管理员"},
        {"name": "周九", "email": "zhoujiu@company.com", "role": "质量审核"},
        {"name": "吴十", "email": "wushi@company.com", "role": "合规专员"},
    ]
    result = []
    for u in users:
        user = User(**u)
        db.add(user)
        result.append(user)
    db.commit()
    return result


def seed_batches(db):
    batches = [
        {"code": "BATCH-2024-001", "name": "2024年度合同审查批次", "status": StatusEnum.in_progress},
        {"code": "BATCH-2024-002", "name": "2024年度资质审核批次", "status": StatusEnum.pending},
        {"code": "BATCH-2024-003", "name": "Q1合同续约批次", "status": StatusEnum.completed},
        {"code": "BATCH-2024-004", "name": "供应商准入批次", "status": StatusEnum.exception},
        {"code": "BATCH-2024-005", "name": "客户尽职调查批次", "status": StatusEnum.in_progress},
    ]
    result = []
    for b in batches:
        batch = Batch(**b)
        db.add(batch)
        result.append(batch)
    db.commit()
    return result


def seed_document_requests(db, users, batches):
    base_date = datetime.utcnow()
    docs = [
        {
            "code": "DOC-2024-0001", "name": "供应商采购合同文档请求", "status": StatusEnum.completed,
            "responsible_name": "张三", "batch_id": batches[0].id, "impact_scope": "采购部门",
            "deadline": base_date - timedelta(days=5), "description": "供应商准入及采购流程文档"
        },
        {
            "code": "DOC-2024-0002", "name": "客户资质审核文档请求", "status": StatusEnum.in_progress,
            "responsible_name": "李四", "batch_id": batches[1].id, "impact_scope": "销售部门",
            "deadline": base_date + timedelta(days=7), "description": "客户资质证明文件"
        },
        {
            "code": "DOC-2024-0003", "name": "合同续约文档请求", "status": StatusEnum.pending,
            "responsible_name": "王五", "batch_id": batches[2].id, "impact_scope": "运营部门",
            "deadline": base_date + timedelta(days=14), "description": "年度合同续约材料"
        },
        {
            "code": "DOC-2024-0004", "name": "供应商准入文档请求", "status": StatusEnum.exception,
            "responsible_name": "赵六", "batch_id": batches[3].id, "impact_scope": "采购部门",
            "deadline": base_date - timedelta(days=3), "description": "新供应商准入审核"
        },
        {
            "code": "DOC-2024-0005", "name": "客户尽职调查文档请求", "status": StatusEnum.in_progress,
            "responsible_name": "张三", "batch_id": batches[4].id, "impact_scope": "风控部门",
            "deadline": base_date + timedelta(days=10), "description": "客户背景调查材料"
        },
        {
            "code": "DOC-2024-0006", "name": "项目验收文档请求", "status": StatusEnum.pending,
            "responsible_name": "李四", "batch_id": batches[0].id, "impact_scope": "项目部",
            "deadline": base_date + timedelta(days=3), "description": "IT项目验收文档"
        },
        {
            "code": "DOC-2024-0007", "name": "资质变更文档请求", "status": StatusEnum.blocked,
            "responsible_name": "王五", "batch_id": batches[1].id, "impact_scope": "行政部门",
            "deadline": base_date + timedelta(days=1), "description": "营业执照变更材料"
        },
        {
            "code": "DOC-2024-0008", "name": "合规审计文档请求", "status": StatusEnum.in_progress,
            "responsible_name": "赵六", "batch_id": batches[4].id, "impact_scope": "审计部",
            "deadline": base_date + timedelta(days=21), "description": "年度合规审计材料"
        },
        {
            "code": "DOC-2024-0009", "name": "数据保护文档请求", "status": StatusEnum.pending,
            "responsible_name": "钱七", "batch_id": batches[0].id, "impact_scope": "IT部门",
            "deadline": base_date + timedelta(days=5), "description": "GDPR合规材料"
        },
        {
            "code": "DOC-2024-0010", "name": "知识产权文档请求", "status": StatusEnum.completed,
            "responsible_name": "孙八", "batch_id": batches[2].id, "impact_scope": "法务部",
            "deadline": base_date - timedelta(days=10), "description": "专利及商标材料"
        },
    ]
    result = []
    for d in docs:
        doc = DocumentRequest(**d)
        db.add(doc)
        result.append(doc)
    db.commit()
    return result


def seed_deadlines(db, users):
    base_date = datetime.utcnow()
    deadlines = [
        {"code": "DDL-2024-001", "name": "采购合同截止日期", "status": StatusEnum.completed,
         "responsible_name": "张三", "impact_scope": "采购部门",
         "deadline_time": base_date - timedelta(days=5), "source_channel": SourceChannelEnum.manual},
        {"code": "DDL-2024-002", "name": "客户审核截止日期", "status": StatusEnum.in_progress,
         "responsible_name": "李四", "impact_scope": "销售部门",
         "deadline_time": base_date + timedelta(days=7), "source_channel": SourceChannelEnum.api},
        {"code": "DDL-2024-003", "name": "合同续约截止日期", "status": StatusEnum.pending,
         "responsible_name": "王五", "impact_scope": "运营部门",
         "deadline_time": base_date + timedelta(days=14), "source_channel": SourceChannelEnum.manual},
        {"code": "DDL-2024-004", "name": "供应商准入截止日期", "status": StatusEnum.exception,
         "responsible_name": "赵六", "impact_scope": "采购部门",
         "deadline_time": base_date - timedelta(days=3), "source_channel": SourceChannelEnum.batch},
        {"code": "DDL-2024-005", "name": "尽职调查截止日期", "status": StatusEnum.in_progress,
         "responsible_name": "张三", "impact_scope": "风控部门",
         "deadline_time": base_date + timedelta(days=10), "source_channel": SourceChannelEnum.system_import},
        {"code": "DDL-2024-006", "name": "项目验收截止日期", "status": StatusEnum.pending,
         "responsible_name": "李四", "impact_scope": "项目部",
         "deadline_time": base_date + timedelta(days=3), "source_channel": SourceChannelEnum.manual},
        {"code": "DDL-2024-007", "name": "资质变更截止日期", "status": StatusEnum.blocked,
         "responsible_name": "王五", "impact_scope": "行政部门",
         "deadline_time": base_date + timedelta(days=1), "source_channel": SourceChannelEnum.api},
        {"code": "DDL-2024-008", "name": "合规审计截止日期", "status": StatusEnum.in_progress,
         "responsible_name": "赵六", "impact_scope": "审计部",
         "deadline_time": base_date + timedelta(days=21), "source_channel": SourceChannelEnum.manual},
        {"code": "DDL-2024-009", "name": "数据保护截止日期", "status": StatusEnum.pending,
         "responsible_name": "钱七", "impact_scope": "IT部门",
         "deadline_time": base_date + timedelta(days=5), "source_channel": SourceChannelEnum.batch},
        {"code": "DDL-2024-010", "name": "知识产权截止日期", "status": StatusEnum.completed,
         "responsible_name": "孙八", "impact_scope": "法务部",
         "deadline_time": base_date - timedelta(days=10), "source_channel": SourceChannelEnum.manual},
        {"code": "DDL-2024-011", "name": "安全评估截止日期", "status": StatusEnum.pending,
         "responsible_name": "周九", "impact_scope": "安全部",
         "deadline_time": base_date + timedelta(days=8), "source_channel": SourceChannelEnum.system_import},
        {"code": "DDL-2024-012", "name": "隐私政策截止日期", "status": StatusEnum.in_progress,
         "responsible_name": "吴十", "impact_scope": "合规部",
         "deadline_time": base_date + timedelta(days=12), "source_channel": SourceChannelEnum.api},
    ]
    result = []
    for d in deadlines:
        deadline = Deadline(**d)
        db.add(deadline)
        result.append(deadline)
    db.commit()
    return result


def seed_materials(db, users, docs):
    base_date = datetime.utcnow()
    materials = [
        {"code": "MAT-2024-001", "name": "供应商营业执照", "status": StatusEnum.completed,
         "responsible_name": "张三", "deadline": base_date - timedelta(days=5),
         "source_channel": SourceChannelEnum.manual, "amount": None, "quantity": 1,
         "document_request_id": docs[0].id},
        {"code": "MAT-2024-002", "name": "供应商资质证书", "status": StatusEnum.completed,
         "responsible_name": "张三", "deadline": base_date - timedelta(days=3),
         "source_channel": SourceChannelEnum.manual, "amount": None, "quantity": 3,
         "document_request_id": docs[0].id},
        {"code": "MAT-2024-003", "name": "客户身份证件", "status": StatusEnum.in_progress,
         "responsible_name": "李四", "deadline": base_date + timedelta(days=7),
         "source_channel": SourceChannelEnum.api, "amount": None, "quantity": 2,
         "document_request_id": docs[1].id},
        {"code": "MAT-2024-004", "name": "客户银行流水", "status": StatusEnum.pending,
         "responsible_name": "李四", "deadline": base_date + timedelta(days=5),
         "source_channel": SourceChannelEnum.manual, "amount": 500000.00, "quantity": None,
         "document_request_id": docs[1].id},
        {"code": "MAT-2024-005", "name": "合同原件", "status": StatusEnum.pending,
         "responsible_name": "王五", "deadline": base_date + timedelta(days=14),
         "source_channel": SourceChannelEnum.manual, "amount": None, "quantity": 5,
         "document_request_id": docs[2].id},
        {"code": "MAT-2024-006", "name": "供应商申请表", "status": StatusEnum.exception,
         "responsible_name": "赵六", "deadline": base_date - timedelta(days=3),
         "source_channel": SourceChannelEnum.batch, "amount": None, "quantity": 1,
         "document_request_id": docs[3].id},
        {"code": "MAT-2024-007", "name": "法人委托书", "status": StatusEnum.blocked,
         "responsible_name": "王五", "deadline": base_date + timedelta(days=1),
         "source_channel": SourceChannelEnum.api, "amount": None, "quantity": 1,
         "document_request_id": docs[6].id},
        {"code": "MAT-2024-008", "name": "风控评估报告", "status": StatusEnum.in_progress,
         "responsible_name": "钱七", "deadline": base_date + timedelta(days=10),
         "source_channel": SourceChannelEnum.system_import, "amount": 1000000.00, "quantity": None,
         "document_request_id": docs[4].id},
        {"code": "MAT-2024-009", "name": "IT系统截图", "status": StatusEnum.pending,
         "responsible_name": "李四", "deadline": base_date + timedelta(days=3),
         "source_channel": SourceChannelEnum.manual, "amount": None, "quantity": 10,
         "document_request_id": docs[5].id},
        {"code": "MAT-2024-010", "name": "专利证书", "status": StatusEnum.completed,
         "responsible_name": "孙八", "deadline": base_date - timedelta(days=10),
         "source_channel": SourceChannelEnum.manual, "amount": None, "quantity": 2,
         "document_request_id": docs[9].id},
        {"code": "MAT-2024-011", "name": "数据处理协议", "status": StatusEnum.pending,
         "responsible_name": "吴十", "deadline": base_date + timedelta(days=5),
         "source_channel": SourceChannelEnum.api, "amount": None, "quantity": 1,
         "document_request_id": docs[8].id},
        {"code": "MAT-2024-012", "name": "安全测试报告", "status": StatusEnum.in_progress,
         "responsible_name": "周九", "deadline": base_date + timedelta(days=8),
         "source_channel": SourceChannelEnum.batch, "amount": 50000.00, "quantity": None,
         "document_request_id": None},
    ]
    result = []
    for m in materials:
        material = MaterialList(**m)
        db.add(material)
        result.append(material)
    db.commit()
    return result


def seed_business_backgrounds(db, users):
    backgrounds = [
        {"code": "BG-2024-001", "name": "供应商准入业务背景", "status": StatusEnum.completed,
         "responsible_name": "张三", "source_channel": SourceChannelEnum.manual,
         "amount": 5000000.00, "version": 1},
        {"code": "BG-2024-002", "name": "客户尽调业务背景", "status": StatusEnum.in_progress,
         "responsible_name": "李四", "source_channel": SourceChannelEnum.api,
         "amount": 10000000.00, "version": 2},
        {"code": "BG-2024-003", "name": "合同续约业务背景", "status": StatusEnum.pending,
         "responsible_name": "王五", "source_channel": SourceChannelEnum.manual,
         "amount": 3000000.00, "version": 1},
        {"code": "BG-2024-004", "name": "项目合作业务背景", "status": StatusEnum.exception,
         "responsible_name": "赵六", "source_channel": SourceChannelEnum.batch,
         "amount": 8000000.00, "version": 3},
        {"code": "BG-2024-005", "name": "数据合作业务背景", "status": StatusEnum.in_progress,
         "responsible_name": "钱七", "source_channel": SourceChannelEnum.system_import,
         "amount": 2000000.00, "version": 1},
        {"code": "BG-2024-006", "name": "采购供应链业务背景", "status": StatusEnum.pending,
         "responsible_name": "孙八", "source_channel": SourceChannelEnum.manual,
         "amount": 15000000.00, "version": 2},
        {"code": "BG-2024-007", "name": "合规审计业务背景", "status": StatusEnum.in_progress,
         "responsible_name": "周九", "source_channel": SourceChannelEnum.api,
         "amount": None, "version": 1},
        {"code": "BG-2024-008", "name": "知识产权业务背景", "status": StatusEnum.completed,
         "responsible_name": "吴十", "source_channel": SourceChannelEnum.manual,
         "amount": 1000000.00, "version": 1},
    ]
    result = []
    for b in backgrounds:
        bg = BusinessBackground(**b)
        db.add(bg)
        result.append(bg)
    db.commit()
    return result


def seed_legal_opinions(db, users):
    opinions = [
        {"code": "LO-2024-001", "name": "供应商准入法务意见", "status": StatusEnum.completed,
         "responsible_name": "赵六", "amount": None, "version": 1,
         "risk_level": RiskLevelEnum.medium, "content": "同意供应商准入，建议加强合同条款"},
        {"code": "LO-2024-002", "name": "客户尽调法务意见", "status": StatusEnum.in_progress,
         "responsible_name": "张三", "amount": None, "version": 1,
         "risk_level": RiskLevelEnum.high, "content": "需要补充更多背景调查材料"},
        {"code": "LO-2024-003", "name": "合同续约法务意见", "status": StatusEnum.pending,
         "responsible_name": "王五", "amount": None, "version": 1,
         "risk_level": RiskLevelEnum.low, "content": "标准续约流程，无重大风险"},
        {"code": "LO-2024-004", "name": "项目合作法务意见", "status": StatusEnum.exception,
         "responsible_name": "赵六", "amount": 8000000.00, "version": 2,
         "risk_level": RiskLevelEnum.critical, "content": "存在重大合规风险，需暂停项目"},
        {"code": "LO-2024-005", "name": "数据合作法务意见", "status": StatusEnum.in_progress,
         "responsible_name": "钱七", "amount": None, "version": 1,
         "risk_level": RiskLevelEnum.medium, "content": "GDPR合规性需要评估"},
        {"code": "LO-2024-006", "name": "采购供应链法务意见", "status": StatusEnum.pending,
         "responsible_name": "孙八", "amount": 15000000.00, "version": 1,
         "risk_level": RiskLevelEnum.low, "content": "常规采购合同，无特殊风险"},
        {"code": "LO-2024-007", "name": "知识产权法务意见", "status": StatusEnum.completed,
         "responsible_name": "周九", "amount": None, "version": 1,
         "risk_level": RiskLevelEnum.low, "content": "专利和商标保护完善"},
        {"code": "LO-2024-008", "name": "安全合规法务意见", "status": StatusEnum.in_progress,
         "responsible_name": "吴十", "amount": None, "version": 1,
         "risk_level": RiskLevelEnum.high, "content": "需要完善数据安全措施"},
    ]
    result = []
    for o in opinions:
        opinion = LegalOpinion(**o)
        db.add(opinion)
        result.append(opinion)
    db.commit()
    return result


def seed_supplement_tasks(db, users, docs):
    tasks = [
        {"code": "SUP-2024-001", "name": "补充供应商银行流水", "status": StatusEnum.completed,
         "responsible_name": "张三", "version": 1, "risk_level": RiskLevelEnum.low,
         "conclusion": "已补充完整银行流水材料"},
        {"code": "SUP-2024-002", "name": "补充客户征信报告", "status": StatusEnum.in_progress,
         "responsible_name": "李四", "version": 1, "risk_level": RiskLevelEnum.medium,
         "conclusion": None},
        {"code": "SUP-2024-003", "name": "补充合同签字页", "status": StatusEnum.pending,
         "responsible_name": "王五", "version": 1, "risk_level": RiskLevelEnum.low,
         "conclusion": None},
        {"code": "SUP-2024-004", "name": "重新提交供应商申请", "status": StatusEnum.exception,
         "responsible_name": "赵六", "version": 2, "risk_level": RiskLevelEnum.high,
         "conclusion": "材料不符合要求，需重新准备"},
        {"code": "SUP-2024-005", "name": "补充风控评估数据", "status": StatusEnum.in_progress,
         "responsible_name": "钱七", "version": 1, "risk_level": RiskLevelEnum.medium,
         "conclusion": None},
        {"code": "SUP-2024-006", "name": "补充IT系统文档", "status": StatusEnum.pending,
         "responsible_name": "李四", "version": 1, "risk_level": RiskLevelEnum.low,
         "conclusion": None},
        {"code": "SUP-2024-007", "name": "补充法人授权文件", "status": StatusEnum.blocked,
         "responsible_name": "王五", "version": 1, "risk_level": RiskLevelEnum.high,
         "conclusion": "授权文件格式不符合要求"},
        {"code": "SUP-2024-008", "name": "补充安全测试资质", "status": StatusEnum.pending,
         "responsible_name": "周九", "version": 1, "risk_level": RiskLevelEnum.medium,
         "conclusion": None},
    ]
    result = []
    for t in tasks:
        task = SupplementTask(**t)
        db.add(task)
        result.append(task)
    db.commit()
    return result


def seed_transfer_records(db, users, docs):
    records = [
        {"code": "TRF-2024-001", "name": "文档请求创建流转", "status": StatusEnum.completed,
         "responsible_name": "张三", "risk_level": RiskLevelEnum.low,
         "conclusion": "文档请求已创建并分配", "review_comment": "同意",
         "document_request_id": docs[0].id},
        {"code": "TRF-2024-002", "name": "材料审核流转", "status": StatusEnum.completed,
         "responsible_name": "李四", "risk_level": RiskLevelEnum.medium,
         "conclusion": "材料审核通过", "review_comment": "审核通过",
         "document_request_id": docs[1].id},
        {"code": "TRF-2024-003", "name": "法务意见流转", "status": StatusEnum.in_progress,
         "responsible_name": "王五", "risk_level": RiskLevelEnum.medium,
         "conclusion": None, "review_comment": None,
         "document_request_id": docs[2].id},
        {"code": "TRF-2024-004", "name": "异常处理流转", "status": StatusEnum.exception,
         "responsible_name": "赵六", "risk_level": RiskLevelEnum.high,
         "conclusion": "发现重大合规问题", "review_comment": "需要重新评估",
         "document_request_id": docs[3].id},
        {"code": "TRF-2024-005", "name": "尽职调查流转", "status": StatusEnum.in_progress,
         "responsible_name": "张三", "risk_level": RiskLevelEnum.medium,
         "conclusion": None, "review_comment": None,
         "document_request_id": docs[4].id},
        {"code": "TRF-2024-006", "name": "项目验收流转", "status": StatusEnum.pending,
         "responsible_name": "李四", "risk_level": RiskLevelEnum.low,
         "conclusion": None, "review_comment": None,
         "document_request_id": docs[5].id},
        {"code": "TRF-2024-007", "name": "资质变更流转", "status": StatusEnum.blocked,
         "responsible_name": "王五", "risk_level": RiskLevelEnum.high,
         "conclusion": "缺少关键材料", "review_comment": "需要补充",
         "document_request_id": docs[6].id},
        {"code": "TRF-2024-008", "name": "合规审计流转", "status": StatusEnum.in_progress,
         "responsible_name": "赵六", "risk_level": RiskLevelEnum.medium,
         "conclusion": None, "review_comment": None,
         "document_request_id": docs[7].id},
    ]
    result = []
    for r in records:
        record = TransferRecord(**r)
        db.add(record)
        result.append(record)
    db.commit()
    return result


def seed_archive_directories(db, users):
    archives = [
        {"code": "ARC-2024-001", "name": "供应商准入归档", "status": StatusEnum.archived,
         "responsible_name": "孙八", "conclusion": "准入完成",
         "review_comment": "同意归档", "evidence_link": "/archives/supplier-2024-001"},
        {"code": "ARC-2024-002", "name": "客户尽调归档", "status": StatusEnum.in_progress,
         "responsible_name": "张三", "conclusion": None,
         "review_comment": None, "evidence_link": None},
        {"code": "ARC-2024-003", "name": "合同续约归档", "status": StatusEnum.pending,
         "responsible_name": "王五", "conclusion": None,
         "review_comment": None, "evidence_link": None},
        {"code": "ARC-2024-004", "name": "知识产权归档", "status": StatusEnum.archived,
         "responsible_name": "孙八", "conclusion": "知识产权保护完成",
         "review_comment": "归档完成", "evidence_link": "/archives/ip-2024-001"},
        {"code": "ARC-2024-005", "name": "数据合规归档", "status": StatusEnum.pending,
         "responsible_name": "吴十", "conclusion": None,
         "review_comment": None, "evidence_link": None},
        {"code": "ARC-2024-006", "name": "安全测试归档", "status": StatusEnum.in_progress,
         "responsible_name": "周九", "conclusion": None,
         "review_comment": None, "evidence_link": None},
    ]
    result = []
    for a in archives:
        archive = ArchiveDirectory(**a)
        db.add(archive)
        result.append(archive)
    db.commit()
    return result


def seed_all():
    print("Resetting database...")
    reset_database()

    db = SessionLocal()
    try:
        print("Seeding users...")
        users = seed_users(db)

        print("Seeding batches...")
        batches = seed_batches(db)

        print("Seeding document requests...")
        docs = seed_document_requests(db, users, batches)

        print("Seeding deadlines...")
        deadlines = seed_deadlines(db, users)

        print("Seeding materials...")
        materials = seed_materials(db, users, docs)

        print("Seeding business backgrounds...")
        backgrounds = seed_business_backgrounds(db, users)

        print("Seeding legal opinions...")
        opinions = seed_legal_opinions(db, users)

        print("Seeding supplement tasks...")
        tasks = seed_supplement_tasks(db, users, docs)

        print("Seeding transfer records...")
        records = seed_transfer_records(db, users, docs)

        print("Seeding archive directories...")
        archives = seed_archive_directories(db, users)

        print(f"Seeded {len(users)} users")
        print(f"Seeded {len(batches)} batches")
        print(f"Seeded {len(docs)} document requests")
        print(f"Seeded {len(deadlines)} deadlines")
        print(f"Seeded {len(materials)} materials")
        print(f"Seeded {len(backgrounds)} business backgrounds")
        print(f"Seeded {len(opinions)} legal opinions")
        print(f"Seeded {len(tasks)} supplement tasks")
        print(f"Seeded {len(records)} transfer records")
        print(f"Seeded {len(archives)} archive directories")
        print("Seed completed successfully!")

    finally:
        db.close()


if __name__ == "__main__":
    seed_all()
