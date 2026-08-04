return function()
  require('obsidian').setup({
    daily_notes = {
      enabled = true,
      folder = "journals",
      template = "templates/Daily.md",
      default_tags = { "daily" },
    },
    ui = {
      enable = false,
    },
    legacy_commands = false, -- this will be removed in 4.0.0
    workspaces = {
      {
        name = "Notes",
        path = "~/workspace/Notes/",
      },
    },
    picker = {
      name = "telescope.nvim",
    },
    note_id_func = function(title)
      return title
    end
  })
end
