-- TweenDirector: small lifecycle-safe tween coordinator for Roblox UI.
-- Place as a ModuleScript and require from a client UI controller.
-- Call :Destroy() when the owning screen/controller is destroyed.

local TweenService = game:GetService("TweenService")

local TweenDirector = {}
TweenDirector.__index = TweenDirector

function TweenDirector.new()
    return setmetatable({
        _active = {},
        _destroyed = false,
    }, TweenDirector)
end

function TweenDirector:Cancel(key)
    local record = self._active[key]
    if not record then
        return
    end

    self._active[key] = nil
    if record.completed then
        record.completed:Disconnect()
    end
    record.tween:Cancel()
end

function TweenDirector:Play(key, instance, tweenInfo, goals, onCompleted)
    assert(type(key) == "string" and key ~= "", "key must be a non-empty string")
    assert(typeof(instance) == "Instance", "instance must be an Instance")
    assert(typeof(tweenInfo) == "TweenInfo", "tweenInfo must be TweenInfo")
    assert(type(goals) == "table", "goals must be a table")

    if self._destroyed or instance.Parent == nil then
        return nil
    end

    self:Cancel(key)

    local tween = TweenService:Create(instance, tweenInfo, goals)
    local record = { tween = tween, completed = nil }
    self._active[key] = record

    record.completed = tween.Completed:Connect(function(playbackState)
        if self._active[key] ~= record then
            return
        end

        self._active[key] = nil
        record.completed:Disconnect()
        record.completed = nil

        if onCompleted then
            onCompleted(playbackState)
        end
    end)

    tween:Play()
    return tween
end

function TweenDirector:Destroy()
    if self._destroyed then
        return
    end
    self._destroyed = true

    local keys = {}
    for key in pairs(self._active) do
        table.insert(keys, key)
    end

    for _, key in ipairs(keys) do
        self:Cancel(key)
    end
end

return TweenDirector
