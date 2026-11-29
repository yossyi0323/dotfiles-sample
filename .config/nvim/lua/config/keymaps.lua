-- Keymaps are automatically loaded on the VeryLazy event
-- Default keymaps that are always set: https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/config/keymaps.lua
-- Add any additional keymaps here

vim.keymap.set("n", "<leader>fy", function()
  local path = vim.fn.expand("%:p")
  if path == "" then
    vim.notify("コピーするファイルパスがありません", vim.log.levels.WARN)
    return
  end
  vim.fn.setreg("+", path)
  vim.notify("コピーしました: " .. path)
end, { desc = "Copy absolute file path" })
