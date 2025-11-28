select 
	op.id
	, c.name
	, u.name
	, op.description
	, op.date
from tb_operations op
join tb_users u on u.id = op.user_id
join tb_company c on c.id = op.company_id
where op.status = 1
and op.date  BETWEEN '$startDate' AND '$endDate'
$filter