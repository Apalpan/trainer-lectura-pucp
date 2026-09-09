alter table public.tl_content_imports
  drop constraint if exists tl_content_imports_file_name_check;

alter table public.tl_content_imports
  add constraint tl_content_imports_file_name_check
  check (file_name ~* '\.md$' and char_length(file_name) between 4 and 180);
