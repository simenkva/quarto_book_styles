-- PDF (LaTeX) counterparts of the book's HTML-only styling. Runs at
-- post-render, when shortcodes in style attributes have been resolved. (The
-- brand-… LaTeX colors are defined in _brand-pdf.tex, see make_brand_styles.py.)
--
-- * [Recommended]{.exercise-recommended} becomes \recommendedbadge (pdf-header.tex).
-- * [ ]{.swatch style="background-color: #…"} becomes a color swatch.
-- * Spans with an inline font-family, font-weight, font-style or font-size,
--   as in the font specimens of index.qmd, get the matching LaTeX fonts.

if not quarto.doc.is_format("latex") then
  return {}
end

-- Font commands for the families declared in _brand.yml.
local function fontCommands(style)
  local family = style:match("font%-family:%s*'([^']+)'") or
    style:match('font%-family:%s*"([^"]+)"') or
    style:match("font%-family:%s*([^;,]+)")
  local weight = tonumber(style:match("font%-weight:%s*(%d+)") or "")
  local italic = style:match("font%-style:%s*italic") ~= nil
  local size = tonumber(style:match("font%-size:%s*([%d%.]+)em") or "")
  if family == nil and weight == nil and not italic and size == nil then
    return nil
  end

  local commands = {}
  if family == "Roboto Condensed" then
    if weight == 500 then
      table.insert(commands, "\\headingfont\\mdseries")
    else
      table.insert(commands, "\\sffamily")
    end
  elseif family == "STIX Two Text" then
    table.insert(commands, "\\rmfamily")
  end
  if weight ~= nil and weight ~= 500 then
    table.insert(commands, weight >= 600 and "\\bfseries" or "\\mdseries")
  end
  table.insert(commands, italic and "\\itshape" or "\\upshape")
  if size ~= nil and size >= 1.2 then
    table.insert(commands, "\\large")
  end
  return table.concat(commands)
end

local function wrap(before, content, after)
  local result = pandoc.Inlines({ pandoc.RawInline("latex", before) })
  result:extend(content)
  result:insert(pandoc.RawInline("latex", after))
  return result
end

return {
  {
    Span = function(span)
      if span.classes:includes("exercise-recommended") then
        return wrap("\\recommendedbadge{", span.content, "}")
      end
      local style = span.attributes.style or ""
      if span.classes:includes("swatch") then
        local hex = style:match("background%-color:%s*#(%x%x%x%x%x%x)")
        if hex then
          return pandoc.RawInline("latex", string.format("\\swatch{%s}", hex:upper()))
        end
      end
      local commands = fontCommands(style)
      if commands then
        return wrap("{" .. commands .. "{}", span.content, "}")
      end
    end,
  },
}
