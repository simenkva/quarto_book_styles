-- "Recommended" badge for exercises marked :::{#exr-… .recommended}.
--
-- Registered twice in _quarto.yml; each part only matches at its own stage.
-- * pre-ast, PDF: while the exercise is still a plain div, put
--   \recommendedexercisetrue before it; pdf-header.tex then adds the badge
--   after the exercise number.
-- * post-render, HTML: after Quarto has numbered the exercise and assembled
--   its title, insert the badge span into the title.
function Div(el)
  if quarto.doc.is_format("latex")
      and el.identifier:match("^exr%-")
      and el.classes:includes("recommended") then
    return { pandoc.RawBlock("latex", "\\recommendedexercisetrue"), el }
  end

  if not quarto.doc.is_format("html")
      or not el.classes:includes("exercise")
      or not el.classes:includes("recommended") then
    return nil
  end

  local paragraph = el.content[1]
  if not paragraph or paragraph.t ~= "Para" then return nil end
  local title = paragraph.content[1]
  if not title or title.t ~= "Span"
      or not title.classes:includes("theorem-title") then return nil end
  local heading = title.content[1]
  if not heading or heading.t ~= "Strong" then return nil end

  local badge = pandoc.Span("Recommended", pandoc.Attr("", {"exercise-recommended"}))
  for i, inline in ipairs(heading.content) do
    if inline.t == "Str" and inline.text == "(" then
      heading.content:insert(i, badge)
      heading.content:insert(i + 1, pandoc.Space())
      return el
    end
  end
  -- Exercises without a heading still receive the badge after their number.
  heading.content:insert(pandoc.Space())
  heading.content:insert(badge)
  return el
end
