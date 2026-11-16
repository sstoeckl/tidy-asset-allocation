-- Pilot chapters (pilot/NN-slug.qmd) render standalone, outside the book, so
-- a reference to another chapter (@sec-12-constraints-theory, @eq-25-se) has
-- no target and Quarto would print "?@sec-12-...". This filter runs before
-- Quarto resolves cross-references and turns every reference whose chapter
-- number differs from the file's own into "Chapter N" or "Appendix X", linked
-- to the live draft. The pilot source keeps the book's reference syntax, so a
-- pilot file moves into chapters/ without edits to its references.
--
-- Numbers are the draft's present chapter numbers, whatever position the
-- pilot assumes for itself.

local SITE = "https://www.tidy-pm.com/dev/chapters/"

local CHAPTER = {
  ["01"] = "01-setting-up", ["02"] = "02-notation-and-data",
  ["03"] = "03-return-risk-and-the-investor", ["04"] = "04-descriptive-analysis",
  ["05"] = "05-factor-models", ["06"] = "06-expected-returns",
  ["07"] = "07-covariance-matrix", ["08"] = "08-estimation-error",
  ["09"] = "09-mean-variance", ["10"] = "10-risk-measures",
  ["11"] = "11-higher-moments", ["12"] = "12-constraints",
  ["13"] = "13-solvers", ["14"] = "14-risk-based-allocation",
  ["15"] = "15-hierarchical-allocation", ["16"] = "16-signals-and-forecasts",
  ["17"] = "17-expressing-views", ["18"] = "18-parametric-policies",
  ["19"] = "19-regimes", ["20"] = "20-sustainability",
  ["21"] = "21-equity-sleeve", ["22"] = "22-fixed-income-sleeve",
  ["23"] = "23-rebalancing", ["24"] = "24-benchmarks-and-active-risk",
  ["25"] = "25-backtesting", ["26"] = "26-forecast-error-cost",
  ["27"] = "27-decision-aware-forecasting", ["28"] = "28-robustness",
}

local APPENDIX = {
  ["90"]  = { "A", "90-data-description" }, ["91"]  = { "B", "91-proofs" },
  ["92"]  = { "C", "92-solver-matrix" },    ["93"]  = { "D", "93-package-notes" },
  ["94"]  = { "E", "94-r-primer" },         ["95"]  = { "F", "95-coverage-ledger" },
  ["96"]  = { "G", "96-solutions" },        ["965"] = { "H", "965-scenario-analysis" },
  ["966"] = { "I", "966-teaching-with-this-book" },
}

local input = (quarto and quarto.doc and quarto.doc.input_file) or ""
-- Windows hands over the path with its own separator (character 92).
input = input:gsub(string.char(92), "/")
local own = input:match("pilot/(%d%d)%-[%w%-]+%.qmd$")

if not own then
  return {}
end

local function target(id)
  local num = id:match("^%a+%-(%d+)%-") or id:match("^%a+%-(%d+)$")
  if not num or num == own then return nil end
  if CHAPTER[num] then
    return "Chapter " .. tostring(tonumber(num)), SITE .. CHAPTER[num] .. ".html"
  end
  if APPENDIX[num] then
    return "Appendix " .. APPENDIX[num][1], SITE .. APPENDIX[num][2] .. ".html"
  end
  return nil
end

local PREFIX = { sec = true, eq = true, fig = true, tbl = true }

function Cite(el)
  local out = pandoc.List()
  local seen = {}
  for _, c in ipairs(el.citations) do
    local kind = c.id:match("^(%a+)%-")
    if not (kind and PREFIX[kind]) then return nil end   -- a real citation: leave it
    local text, url = target(c.id)
    if not text then return nil end                      -- this chapter's own label
    if not seen[text] then
      seen[text] = true
      if #out > 0 then out:insert(pandoc.Str(", ")) end
      out:insert(pandoc.Link(text, url, "", pandoc.Attr("", { "pilot-xref" })))
    end
  end
  return out
end
