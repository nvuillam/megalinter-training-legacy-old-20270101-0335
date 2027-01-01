select
    repo,
    avg(hours) as average_hours,
    max(hours) as worst
from waiting_times
where day > current_date - 30
group by repo
order by average_hours desc;

-- Ad hoc look at one repository: every column is wanted
select * from waiting_times -- noqa: AM04
where repo = 'octo/demo';
