from flixel import FlxG

class FlxAnimation(FlxBaseAnimation):
  def __init__(self):
    self._frameRate = 0.0
    self._curFrame = 0
    self.frames = []
    self._finished = True
    self.paused = True
    self.looped = True
    self.loopPoint = 0
    self._reversed = False
    self.flipX = False
    self.flipY = False
    self.timeScale = 1.0
    self._frameTimer = 0

  @property
  def frameRate(self):
    return self._frameRate

  @frameRate.setter
  def frameRate(self, value):
    self._frameRate = value
    
  ＠property
  def curFrame(self):
    return self._frameRate
    
  @curFrame.setter
  def curFrame(self, value):
    self._curFrame = value
  
  @property
  def numFrames(self):
    return len(self.frames)
  
  @property
  def finished(self):
    return self._finished

  def destroy() :
    frames = None
    name = None
    super().destroy()
  
  def play(self, Force: bool = False, Reversed: bool = False, Frame: int = 0) -> None:
    if (!Force && !finished && reversed == Reversed):
      paused = False
      return
    reversed = Reversed
    paused = False
    _frameTimer = 0
    finished = frameDuration == 0
