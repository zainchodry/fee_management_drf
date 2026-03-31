from datetime import date

def update_fee_record_status(fee_record):
    total = fee_record.total_amount + fee_record.late_fee
    paid = fee_record.paid_amount

    if paid == 0:
        fee_record.status = 'pending'
    elif paid < total:
        fee_record.status = 'partial'
    else:
        fee_record.status = 'paid'

    fee_record.save()


def apply_late_fee(fee_record):
    if date.today() > fee_record.due_date and fee_record.status != 'paid':
        fee_record.late_fee += 100
        fee_record.save()
