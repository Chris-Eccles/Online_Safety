// SQL that publishes homework .txt files exactly as Admin → Homework → Upload would (same parser, same student view),
// filed against a scheme-of-work week so the admin homework plan shows them. Re-running replaces the homework for that
// week in place, keeping its link.
//   node _tools/push_hw.mjs <course> <year> <paper> <sow_id>=<file.txt> ... > hw.sql
import fs from "fs";
import { parseHomework, studentView } from "../hw-core.js";
const [course, year, paper, ...pairs] = process.argv.slice(2);
const lit = (s, t) => { if (s.includes(`$${t}$`)) throw new Error("dollar tag in text"); return `$${t}$${s}$${t}$`; };
const out = [];
for (const p of pairs) {
  const [sow, file] = p.split("=");
  const text = fs.readFileSync(file, "utf8");
  const parsed = parseHomework(text), hw = parsed.homework;
  if (parsed.warnings && parsed.warnings.length) { console.error(file, "WARNINGS:\n " + parsed.warnings.join("\n ")); process.exit(1); }
  const data = JSON.stringify(hw), student = JSON.stringify(studentView(hw));
  out.push(`do $hw$ declare c text; alphabet text := 'abcdefghjkmnpqrstuvwxyz23456789'; i int; begin
  if exists (select 1 from abity.homeworks where course = '${course}' and sow_id = '${sow}') then
    update abity.homeworks set year = ${year}, title = ${lit(hw.title, "t")}, spec = ${lit(hw.spec || "", "s")}, source = ${lit(text, "src")}, data = ${lit(data, "d")}::jsonb,
      student = ${lit(student, "st")}::jsonb, total = ${hw.totalMarks}, paper = ${paper} where course = '${course}' and sow_id = '${sow}';
  else
    loop c := ''; for i in 1..8 loop c := c || substr(alphabet, 1 + floor(random() * length(alphabet))::int, 1); end loop;
      exit when not exists (select 1 from abity.homeworks where code = c); end loop;
    insert into abity.homeworks (code, year, title, spec, source, data, student, total, course, sow_id, paper)
      values (c, ${year}, ${lit(hw.title, "t")}, ${lit(hw.spec || "", "s")}, ${lit(text, "src")}, ${lit(data, "d")}::jsonb, ${lit(student, "st")}::jsonb, ${hw.totalMarks}, '${course}', '${sow}', ${paper});
  end if; end $hw$;`);
  console.error(`${sow}: ${hw.title}, ${hw.totalMarks} marks`);
}
console.log(out.join("\n"));
